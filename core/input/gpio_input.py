from collections.abc import Callable

from gpiozero import Button

from core.input.actions import InputAction
from core.input.base import BaseInput


class GPIOInput(BaseInput):
    def __init__(
        self,
        pin: int,
        action: InputAction,
        *,
        pull_up: bool = True,
        bounce_time: float = 0.08,
    ):
        self.pin = pin
        self.action = action
        self._callback: Callable[[InputAction], None] | None = None

        self.button = Button(
            pin,
            pull_up=pull_up,
            bounce_time=bounce_time,
        )

    def read_action(self) -> InputAction:
        self.button.wait_for_press()
        self.button.wait_for_release()
        return self.action

    def bind(
        self,
        callback: Callable[[InputAction], None],
    ) -> None:
        self._callback = callback
        self.button.when_pressed = self._handle_press

    def _handle_press(self) -> None:
        if self._callback is not None:
            self._callback(self.action)

    def close(self) -> None:
        self.button.when_pressed = None
        self._callback = None
        self.button.close()