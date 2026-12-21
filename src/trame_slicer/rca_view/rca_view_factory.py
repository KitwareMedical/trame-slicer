from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from typing import Generic

from slicer import vtkMRMLApplicationLogic, vtkMRMLLayerDisplayableManager, vtkMRMLScene
from trame_client.widgets.html import Div
from trame_rca.encoders import RcaImageEncoder
from trame_rca.rca import VtkRemoteControlledArea
from trame_rca.schedulers import (
    RcaImageRenderScheduler,
    RcaRenderSchedulerProtocol,
)
from trame_rca.utils import RcaViewAdapter
from trame_rca.widgets.rca import RemoteControlledArea
from trame_server import Server
from trame_server.state import State
from trame_server.utils.asynchronous import create_task
from vtkmodules.util.numpy_support import vtk_to_numpy
from vtkmodules.vtkCommonCore import vtkCommand
from vtkmodules.vtkCommonDataModel import vtkImageData

from trame_slicer.core import ViewManager
from trame_slicer.views import (
    AbstractView,
    AbstractViewChild,
    CursorId,
    IViewFactory,
    ScheduledRenderStrategy,
    SliceView,
    ThreeDView,
    ViewLayout,
    ViewLayoutDefinition,
    ViewType,
)

from .touch_interaction_adapter import TouchInteractionAdapter

try:
    from trame_rca.schedulers import RcaVideoRenderScheduler
except ImportError:
    RcaVideoRenderScheduler = None

logger = logging.getLogger(__name__)


@dataclass
class RcaView(Generic[AbstractViewChild]):
    vuetify_view: RemoteControlledArea
    slicer_view: AbstractViewChild
    view_adapter: RcaViewAdapter


def register_rca_factories(
    view_manager: ViewManager,
    server: Server,
    slice_view_ui_f: Callable[[Server, str, AbstractViewChild], None] | None = None,
    three_d_view_ui_f: Callable[[Server, str, AbstractViewChild], None] | None = None,
    rca_encoder: RcaImageEncoder | str | None = None,
    target_fps: float = 30.0,
    blur_fps: float = 10.0,
    interactive_quality: int = 50,
    rca_event_throttle_s: str | float | None = None,
) -> None:
    """
    Helper function to register all RCA factories to a view manager.
    """
    from trame_slicer.app.ui import (
        create_vertical_slice_view_gutter_ui,
        create_vertical_view_gutter_ui,
    )

    slice_view_ui_f = slice_view_ui_f or create_vertical_slice_view_gutter_ui
    three_d_view_ui_f = three_d_view_ui_f or create_vertical_view_gutter_ui

    for f_type, populate_view_ui_f in [
        (RemoteSliceViewFactory, slice_view_ui_f),
        (RemoteThreeDViewFactory, three_d_view_ui_f),
    ]:
        view_manager.register_factory(
            f_type(
                server,
                rca_encoder=rca_encoder,
                target_fps=target_fps,
                blur_fps=blur_fps,
                interactive_quality=interactive_quality,
                populate_view_ui_f=populate_view_ui_f,
                rca_event_throttle_s=rca_event_throttle_s,
            )
        )


class RcaRenderStrategy(ScheduledRenderStrategy):
    def __init__(self, rca_scheduler: RcaRenderSchedulerProtocol):
        super().__init__()
        self._scheduler = rca_scheduler

    def schedule_render(self):
        super().schedule_render()
        self._scheduler.schedule_render()


class RcaWindow(VtkRemoteControlledArea):
    """
    RCA Window wrapper fixing resize event for 2D views.
    Uses the vtkMRMLLayerDisplayableManager::RenderWindowBufferToImage method for RenderWindow to image
    to avoid unwanted side effects using vtkWindowToImageFilter.
    """

    def __init__(self, vtk_render_window, state: State, active_view_cursor: str):
        super().__init__(vtk_render_window=vtk_render_window)
        self.state = state
        self.active_view_cursor = active_view_cursor
        self.has_layer_dm_rw_to_buffer = hasattr(vtkMRMLLayerDisplayableManager, "RenderWindowBufferToImage")
        self.image_data = vtkImageData()
        self._touch_adapter = TouchInteractionAdapter(self._iren)

    def process_interaction_event(self, event):
        if not self._touch_adapter.try_process_event(event):
            super().process_interaction_event(event)
        with self.state:
            self.state[self.active_view_cursor] = CursorId.from_vtk_cursor_id(
                self._vtk_render_window.GetCurrentCursor()
            ).value

    def process_resize_event(self, width, height):
        super().process_resize_event(width, height)
        self._iren.InvokeEvent(vtkCommand.WindowResizeEvent)

    @property
    def img_cols_rows(self):
        """
        Adaptation of VtkWindow.img_cols_rows replacing the RW to image with
        vtkMRMLLayerDisplayableManager.RenderWindowBufferToImage

        Compared to the VTK filter, the RenderWindowBufferToImage doesn't make any changes to the RW nor its renderers
        or cameras. It will only copy the content of its buffer to the given image data in RGB.

        If RenderWindowBufferToImage is not available, fallback on the VtkWindow default method.
        """
        if not self.has_layer_dm_rw_to_buffer:
            return super().img_cols_rows

        self._vtk_render_window.Render()
        vtkMRMLLayerDisplayableManager.RenderWindowBufferToImage(self._vtk_render_window, self.image_data)

        # Rest of this code is copy / pasted from VtkWindow.img_cols_rows impl with only the image data field variation
        rows, cols, _ = self.image_data.GetDimensions()
        scalars = self.image_data.GetPointData().GetScalars()
        np_image = vtk_to_numpy(scalars)
        np_image = np_image.reshape((cols, rows, -1))
        return np_image[::-1, :, :].copy(), cols, rows


class RemoteViewFactory(IViewFactory):
    def __init__(
        self,
        server: Server,
        view_ctor: Callable,
        view_type: Enum,
        *,
        populate_view_ui_f: (Callable[[Server, str, AbstractViewChild], None] | None) = None,
        target_fps: float | None = None,
        blur_fps: float | None = None,
        interactive_quality: int | None = None,
        rca_encoder: RcaImageEncoder | str | None = None,
        rca_event_throttle_s: str | float | None = None,
    ):
        """
        :param server: Trame server.
        :param view_ctor: Callback responsible for creating the actual Slicer view.
        :param view_type: Type of view which can be created by the factory.
        :param populate_view_ui_f: Callback to populate the RCA HTML view.
        :param target_fps: Focused rendering speed.
        :param blur_fps: Out of focus rendering speed.
        :param interactive_quality: Interactive RCA image encoding quality.
        :param rca_encoder: Encoder type to use for RCA encoding. When None, defaults to TurboJPEG. Values that are
            not in the supported image encode list default to the auto video encoder when vtk-streaming is installed,
            or to TurboJPEG otherwise.
        :param rca_event_throttle_s: Number of wait seconds in between two process events. (default = 10ms / 100FPS)
            The rca_event_throttle_s can be made reactive on a trame state to vary throttle depending on the application
            use case. For instance, for segmentation effects, the throttle should be 10ms but for interactions blocking
            the server, throttle can be made slower to avoid server lagging behind interactions (for instance 100ms).
        """
        super().__init__()
        self._server = server
        self._view_ctor = view_ctor
        self._view_type = view_type

        self._target_fps = target_fps or 30
        self._blur_fps = blur_fps
        self._interactive_quality = interactive_quality or 50
        self._rca_encoder = self._resolve_rca_encoder(rca_encoder)
        self._populate_view_ui_f = populate_view_ui_f
        self._rca_event_throttle_s = rca_event_throttle_s if rca_event_throttle_s is not None else 0.01

    @staticmethod
    def is_vtk_streaming_available() -> bool:
        return RcaVideoRenderScheduler is not None

    @staticmethod
    @lru_cache(maxsize=1)
    def _warn_missing_vtk_streaming_once(fallback_encoder: RcaImageEncoder):
        logger.warning(
            "vtk-streaming is not installed: RCA video encoding is unavailable, falling back to %s.",
            fallback_encoder.value,
        )

    @staticmethod
    def _resolve_rca_encoder(rca_encoder: RcaImageEncoder | str | None) -> RcaImageEncoder | str:
        """
        Resolve the RCA encoder to use, falling back on TurboJPEG when video encoding is unavailable.
        Warn if trying to use video encoder with missing vtkStreaming dependency.
        """
        default_encoder = RcaImageEncoder.TURBO_JPEG

        if rca_encoder is None:
            return default_encoder

        try:
            return RcaImageEncoder(rca_encoder)
        except ValueError:
            pass

        if not RemoteViewFactory.is_vtk_streaming_available():
            RemoteViewFactory._warn_missing_vtk_streaming_once(default_encoder)
            return default_encoder

        return rca_encoder

    def _get_slicer_view(self, view: RcaView) -> AbstractView:
        return view.slicer_view

    def can_create_view(self, view: ViewLayoutDefinition) -> bool:
        return view.view_type == self._view_type

    def _create_view(
        self,
        view: ViewLayoutDefinition,
        scene: vtkMRMLScene,
        app_logic: vtkMRMLApplicationLogic,
    ) -> RcaView:
        from trame_slicer.app.logic import get_view_trame_id

        view_id = view.singleton_tag
        slicer_view: AbstractView = self._view_ctor(
            scene=scene,
            app_logic=app_logic,
            name=view_id,
        )

        slicer_view.set_view_properties(view.properties)

        active_view_cursor = f"{view_id}_active_view_cursor"
        self._server.state.setdefault(active_view_cursor, CursorId.DEFAULT.value)
        rca_window = RcaWindow(
            slicer_view.render_window(),
            state=self._server.state,
            active_view_cursor=active_view_cursor,
        )

        if isinstance(self._rca_encoder, RcaImageEncoder):
            rca_scheduler = RcaImageRenderScheduler(
                window=rca_window,
                interactive_quality=self._interactive_quality,
                rca_encoder=self._rca_encoder,
                target_fps=self._target_fps,
            )
        else:
            rca_scheduler = RcaVideoRenderScheduler(
                window=rca_window,
                target_fps=self._target_fps,
            )

        trame_view_id = get_view_trame_id(self._server, slicer_view)
        with ViewLayout(self._server, template_name=trame_view_id) as vuetify_view:
            self._create_vuetify_ui(
                trame_view_id,
                slicer_view,
                rca_scheduler,
                active_view_cursor=active_view_cursor,
            )

        rca_view_adapter = RcaViewAdapter(
            window=rca_window,
            name=trame_view_id,
            scheduler=rca_scheduler,
            do_schedule_render_on_interaction=False,
        )
        slicer_view.set_scheduled_render(RcaRenderStrategy(rca_scheduler))

        async def init_rca():
            # RCA protocol needs to be registered before the RCA adapter can be added to the server
            await self._server.ready
            self._server.root_server.controller.rc_area_register(rca_view_adapter)

        create_task(init_rca())
        return RcaView(vuetify_view, slicer_view, rca_view_adapter)

    def _create_vuetify_ui(
        self,
        view_id: str,
        slicer_view: AbstractView,
        rca_scheduler: RcaRenderSchedulerProtocol,
        *,
        active_view_cursor: str,
    ):
        from trame_client.widgets.adapter import ClientAdapter

        def set_scheduler_fps(fps: float | None) -> None:
            """
            Update the view target FPS to the given input value if the value is not None.
            """
            if fps is None:
                return
            rca_scheduler.target_fps = fps

        def set_focus_fps(*_):
            set_scheduler_fps(self._target_fps)

        def set_blur_fps(*_):
            set_scheduler_fps(self._blur_fps)

        # As views are not yet displayed, configure the views in blur FPS until first hover
        set_blur_fps()

        adapter = ClientAdapter(self._server)
        with Div(
            style=adapter.style(
                {
                    "position": "relative",
                    "width": "100%",
                    "height": "100%",
                    "overflow": "hidden",
                    "cursor": adapter.expression(f"`${{{active_view_cursor}}}`"),
                }
            ),
            **adapter.events(mouseenter=set_focus_fps, mouseleave=set_blur_fps),
        ):
            RemoteControlledArea(
                name=view_id,
                display=("image" if isinstance(rca_scheduler, RcaImageRenderScheduler) else "video-decoder"),
                style=adapter.style({"position": "relative", "width": "100%", "height": "100%"}),
                send_mouse_move=True,
                event_throttle_ms=adapter.expression(f"Math.ceil(1000.0 * {self._rca_event_throttle_s})"),
            )

            if self._populate_view_ui_f is not None:
                self._populate_view_ui_f(self._server, view_id, slicer_view)


class RemoteThreeDViewFactory(RemoteViewFactory):
    def __init__(self, server: Server, **kwargs):
        super().__init__(server, ThreeDView, view_type=ViewType.THREE_D_VIEW, **kwargs)


class RemoteSliceViewFactory(RemoteViewFactory):
    def __init__(self, server: Server, **kwargs):
        super().__init__(server, SliceView, view_type=ViewType.SLICE_VIEW, **kwargs)
