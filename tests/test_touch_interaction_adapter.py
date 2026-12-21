import pytest
from vtkmodules.vtkCommonCore import vtkCommand
from vtkmodules.vtkRenderingCore import (
    vtkRenderer,
    vtkRenderWindow,
    vtkRenderWindowInteractor,
)

from trame_slicer.rca_view import RcaWindow, TouchInteractionAdapter
from trame_slicer.views import CursorId


def _pinch_event(event_type: str, factor: float, w: int = 400, h: int = 300):
    return {
        "type": event_type,
        "factor": factor,
        "positions": {
            "0": {"x": w / 2 - 20 * factor, "y": h / 2},
            "1": {"x": w / 2 + 20 * factor, "y": h / 2},
        },
        "w": w,
        "h": h,
    }


def _pan_event(event_type: str, translation: tuple[float, float], w: int = 400, h: int = 300):
    return {
        "type": event_type,
        "translation": list(translation),
        "positions": {
            "0": {"x": w / 2 - 50 + translation[0], "y": h / 2},
            "1": {"x": w / 2 + 50 + translation[0], "y": h / 2},
        },
        "w": w,
        "h": h,
    }


def _rotate_event(event_type: str, rotation: float, w: int = 400, h: int = 300):
    return {
        "type": event_type,
        "rotation": rotation,
        "positions": {
            "0": {"x": w / 2 - 20, "y": h / 2},
            "1": {"x": w / 2 + 20, "y": h / 2},
        },
        "w": w,
        "h": h,
    }


@pytest.fixture
def a_standalone_interactor():
    render_window = vtkRenderWindow()
    render_window.SetOffScreenRendering(1)
    render_window.SetSize(400, 300)
    render_window.AddRenderer(vtkRenderer())
    interactor = vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)
    interactor.Initialize()
    return interactor


def test_gesture_events_use_center_position_and_incremental_pan(a_standalone_interactor):
    adapter = TouchInteractionAdapter(a_standalone_interactor)
    events = []

    def record(obj, event_name):
        events.append(
            (
                event_name,
                obj.GetEventPosition(),
                obj.GetTranslation(),
                obj.GetLastTranslation(),
            )
        )

    for event_id in (vtkCommand.StartPanEvent, vtkCommand.PanEvent, vtkCommand.EndPanEvent):
        a_standalone_interactor.AddObserver(event_id, record)

    adapter.try_process_event(_pan_event("StartPan", (0, 0)))
    adapter.try_process_event(_pan_event("Pan", (20, 0)))
    adapter.try_process_event(_pan_event("Pan", (40, 0)))
    adapter.try_process_event(_pan_event("EndPan", (40, 0)))

    pan_events = [event for event in events if event[0] == "PanEvent"]
    assert len(pan_events) == 2
    assert [event[1] for event in pan_events] == [(220, 150), (240, 150)]
    assert all(event[2] == (20.0, 0.0) for event in pan_events)
    assert all(event[3] == (0.0, 0.0) for event in pan_events)


def test_end_rotate_invokes_end_rotate_event(a_standalone_interactor):
    adapter = TouchInteractionAdapter(a_standalone_interactor)
    observed = []
    a_standalone_interactor.AddObserver(vtkCommand.EndRotateEvent, lambda *_: observed.append("EndRotate"))
    a_standalone_interactor.AddObserver(vtkCommand.RenderEvent, lambda *_: observed.append("Render"))

    adapter.try_process_event(_rotate_event("StartRotate", 0))
    adapter.try_process_event(_rotate_event("EndRotate", 30))

    assert observed == ["EndRotate"]


def test_tap_events_are_supported(a_standalone_interactor):
    adapter = TouchInteractionAdapter(a_standalone_interactor)
    observed = []
    a_standalone_interactor.AddObserver(
        vtkCommand.TapEvent,
        lambda obj, event_name: observed.append((event_name, obj.GetEventPosition())),
    )
    a_standalone_interactor.AddObserver(
        vtkCommand.LongTapEvent,
        lambda obj, event_name: observed.append((event_name, obj.GetEventPosition())),
    )

    adapter.try_process_event({"type": "Tap", "position": {"x": 100, "y": 50}, "w": 400, "h": 300})
    adapter.try_process_event({"type": "LongTap", "position": {"x": 50, "y": 100}, "w": 400, "h": 300})

    assert observed == [
        ("TapEvent", (100, 50)),
        ("LongTapEvent", (50, 100)),
    ]


def test_threed_view_touch_pan_split_matches_single_pan(a_threed_view):
    interactor = a_threed_view.interactor()
    adapter = TouchInteractionAdapter(interactor)
    camera = a_threed_view.get_camera_node().GetCamera()
    initial_position = camera.GetPosition()
    initial_focal_point = camera.GetFocalPoint()
    initial_view_up = camera.GetViewUp()

    def pan_focal_point_x(translations):
        camera.SetPosition(initial_position)
        camera.SetFocalPoint(initial_focal_point)
        camera.SetViewUp(initial_view_up)
        adapter.try_process_event(_pan_event("StartPan", (0, 0)))
        for translation in translations:
            adapter.try_process_event(_pan_event("Pan", translation))
        adapter.try_process_event(_pan_event("EndPan", translations[-1]))
        return camera.GetFocalPoint()[0]

    single_pan_x = pan_focal_point_x([(40, 0)])
    split_pan_x = pan_focal_point_x([(20, 0), (40, 0)])

    assert single_pan_x == pytest.approx(split_pan_x)
    assert single_pan_x != pytest.approx(initial_focal_point[0])


def test_threed_view_touch_pinch_uses_cumulative_factor(a_threed_view):
    a_threed_view.set_render_mode_to_orthographic()
    a_threed_view.render()
    camera = a_threed_view.get_camera_node().GetCamera()
    initial_scale = camera.GetParallelScale()

    adapter = TouchInteractionAdapter(a_threed_view.interactor())
    adapter.try_process_event(_pinch_event("StartPinch", 1.0))
    adapter.try_process_event(_pinch_event("Pinch", 1.2))
    adapter.try_process_event(_pinch_event("Pinch", 1.44))
    adapter.try_process_event(_pinch_event("EndPinch", 1.44))

    assert camera.GetParallelScale() == pytest.approx(initial_scale / 1.44)


def test_threed_view_can_pan_after_touch_rotate(a_threed_view):
    camera = a_threed_view.get_camera_node().GetCamera()
    initial_view_up = camera.GetViewUp()
    initial_focal_point = camera.GetFocalPoint()

    adapter = TouchInteractionAdapter(a_threed_view.interactor())
    adapter.try_process_event(_rotate_event("StartRotate", 0))
    adapter.try_process_event(_rotate_event("Rotate", 30))
    adapter.try_process_event(_rotate_event("EndRotate", 30))
    assert camera.GetViewUp() != initial_view_up

    adapter.try_process_event(_pan_event("StartPan", (0, 0)))
    adapter.try_process_event(_pan_event("Pan", (20, 0)))
    adapter.try_process_event(_pan_event("EndPan", (20, 0)))
    assert camera.GetFocalPoint() != initial_focal_point


def test_slice_view_touch_pan_applies_incremental_translation(a_slice_view, a_volume_node):
    a_slice_view.set_background_volume_id(a_volume_node.GetID())
    a_slice_view.fit_view_to_content()
    node = a_slice_view._view_node
    initial_origin = node.GetXYZOrigin()
    xy_to_slice = node.GetXYToSlice()

    adapter = TouchInteractionAdapter(a_slice_view.interactor())
    adapter.try_process_event(_pan_event("StartPan", (0, 0)))
    adapter.try_process_event(_pan_event("Pan", (30, 0)))
    adapter.try_process_event(_pan_event("Pan", (40, 0)))
    adapter.try_process_event(_pan_event("EndPan", (40, 0)))

    assert node.GetXYZOrigin()[0] == pytest.approx(initial_origin[0] - 40 * xy_to_slice.GetElement(0, 0))


def test_slice_view_touch_pinch_uses_relative_scale(a_slice_view, a_volume_node):
    a_slice_view.set_background_volume_id(a_volume_node.GetID())
    a_slice_view.fit_view_to_content()
    initial_fov = a_slice_view._view_node.GetFieldOfView()

    adapter = TouchInteractionAdapter(a_slice_view.interactor())
    adapter.try_process_event(_pinch_event("StartPinch", 1.0))
    adapter.try_process_event(_pinch_event("Pinch", 1.2))
    adapter.try_process_event(_pinch_event("Pinch", 1.44))
    adapter.try_process_event(_pinch_event("EndPinch", 1.44))

    assert a_slice_view._view_node.GetFieldOfView()[0] == pytest.approx(initial_fov[0] / 1.44)


def test_rca_window_forwards_touch_events(a_threed_view):
    class _State(dict):
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

    state = _State(active_view_cursor="default")
    rca_window = RcaWindow(
        a_threed_view.render_window(),
        state=state,
        active_view_cursor="active_view_cursor",
    )
    camera = a_threed_view.get_camera_node().GetCamera()
    initial_focal_point = camera.GetFocalPoint()

    rca_window.process_interaction_event(_pan_event("StartPan", (0, 0)))
    rca_window.process_interaction_event(_pan_event("Pan", (20, 0)))
    rca_window.process_interaction_event(_pan_event("EndPan", (20, 0)))

    assert camera.GetFocalPoint() != initial_focal_point
    expected_cursor = CursorId.from_vtk_cursor_id(a_threed_view.render_window().GetCurrentCursor()).value
    assert state["active_view_cursor"] == expected_cursor
