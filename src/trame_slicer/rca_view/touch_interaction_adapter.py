from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from vtkmodules.vtkCommonCore import vtkCommand
from vtkmodules.vtkRenderingCore import vtkRenderWindowInteractor


class TouchInteractionAdapter:
    """Translate trame-rca touch events to VTK interactor events.

    This adapter is meant to be temporary until the following PRs are addressed and VTK / slicer-core versions
    are bumped to the proper versions.

    See the following PRs for context & update or remove this class and associated tests once trame-slicer is updated:
        - https://gitlab.kitware.com/vtk/vtk/-/merge_requests/13726
        - https://gitlab.kitware.com/vtk/vtk/-/merge_requests/13699
        - https://github.com/Slicer/Slicer/pull/9408
    """

    def __init__(self, interactor: vtkRenderWindowInteractor):
        self._interactor = interactor
        self._last_pan_translation = (0.0, 0.0)
        self._gesture_events = {
            "StartPinch": vtkCommand.StartPinchEvent,
            "Pinch": vtkCommand.PinchEvent,
            "EndPinch": vtkCommand.EndPinchEvent,
            "StartPan": vtkCommand.StartPanEvent,
            "Pan": vtkCommand.PanEvent,
            "EndPan": vtkCommand.EndPanEvent,
            "StartRotate": vtkCommand.StartRotateEvent,
            "Rotate": vtkCommand.RotateEvent,
            "EndRotate": vtkCommand.EndRotateEvent,
        }
        self._tap_events = {
            "Tap": vtkCommand.TapEvent,
            "LongTap": vtkCommand.LongTapEvent,
        }
        self._pan_events = {"StartPan", "Pan", "EndPan"}
        self._pinch_events = {"StartPinch", "Pinch", "EndPinch"}
        self._rotate_events = {"StartRotate", "Rotate", "EndRotate"}
        self._pixel_ratio_tolerance = 1e-5

    def try_process_event(self, event: Mapping[str, Any]) -> bool:
        event_type = event.get("type")
        if event_type in self._gesture_events:
            self._process_gesture_event(event_type, event)
            return True
        if event_type in self._tap_events:
            self._process_tap_event(event_type, event)
            return True
        return False

    def _process_gesture_event(self, event_type: str, event: Mapping[str, Any]) -> None:
        if self._interactor.GetEnabled():
            self._set_event_position(event)

            if event_type in self._pan_events:
                self._set_pan_translation(event_type, event)
            elif event_type in self._pinch_events:
                self._set_pinch_scale(event)
            elif event_type in self._rotate_events:
                self._set_rotation(event)

        self._interactor.InvokeEvent(self._gesture_events[event_type])

    def _process_tap_event(self, event_type: str, event: Mapping[str, Any]) -> None:
        if self._interactor.GetEnabled():
            self._set_event_position(event)
        self._interactor.InvokeEvent(self._tap_events[event_type])

    def _set_pan_translation(self, event_type: str, event: Mapping[str, Any]) -> None:
        translation = event.get("translation")
        current = self._last_pan_translation
        if isinstance(translation, list | tuple) and len(translation) >= 2:
            current = (float(translation[0]), float(translation[1]))

        if event_type == "StartPan":
            delta = (0.0, 0.0)
        else:
            delta = (
                current[0] - self._last_pan_translation[0],
                current[1] - self._last_pan_translation[1],
            )

        self._last_pan_translation = (0.0, 0.0) if event_type == "EndPan" else current

        # Translation=delta and LastTranslation=0 work for both Slicer pan implementations.
        self._interactor.SetTranslation((0.0, 0.0))
        self._interactor.SetTranslation(delta)

    def _set_pinch_scale(self, event: Mapping[str, Any]) -> None:
        factor = event.get("factor", event.get("scale"))
        if factor is not None:
            self._interactor.SetScale(float(factor))

    def _set_rotation(self, event: Mapping[str, Any]) -> None:
        rotation = event.get("rotation")
        if rotation is not None:
            self._interactor.SetRotation(float(rotation))

    def _set_event_position(self, event: Mapping[str, Any]) -> None:
        x, y = self._event_center(event)
        logical_x, logical_y = self._to_logical_position(x, y, event)
        self._interactor.SetEventInformation(logical_x, logical_y)

    def _event_center(self, event: Mapping[str, Any]) -> tuple[float, float]:
        positions = event.get("positions")
        if positions:
            items = positions.values() if isinstance(positions, Mapping) else positions
            points = [
                (float(position["x"]), float(position["y"]))
                for position in items
                if isinstance(position, Mapping) and "x" in position and "y" in position
            ]
            if points:
                count = len(points)
                return (
                    sum(point[0] for point in points) / count,
                    sum(point[1] for point in points) / count,
                )

        position = event.get("position")
        if isinstance(position, Mapping) and "x" in position and "y" in position:
            return float(position["x"]), float(position["y"])

        event_position = self._interactor.GetEventPosition()
        return float(event_position[0]), float(event_position[1])

    def _to_logical_position(self, physical_x: float, physical_y: float, event: Mapping[str, Any]) -> tuple[int, int]:
        width = event.get("w")
        height = event.get("h")
        render_window = self._interactor.GetRenderWindow()
        if not render_window or not width or not height:
            return int(physical_x), int(physical_y)

        render_window_size = render_window.GetSize()
        logical_x = (physical_x / float(width) + self._pixel_ratio_tolerance) * render_window_size[0]
        logical_y = (physical_y / float(height) + self._pixel_ratio_tolerance) * render_window_size[1]
        return int(logical_x), int(logical_y)
