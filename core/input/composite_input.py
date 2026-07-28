from collections.abc import Iterable

from core.input.actions import InputAction
from core.input.base import BaseInput
from core.input.event_queue import InputQueue
from core.input.gpio_input import GPIOInput
from core.input.terminal_input import TerminalInput


class CompositeInput(BaseInput):
    def __init__(
        self,
        terminal_input: TerminalInput,
        gpio_inputs: Iterable[GPIOInput],
        *,
        poll_interval: float = 0.1,
    ):
        self.terminal_input = terminal_input
        self.gpio_inputs = list(gpio_inputs)
        self.poll_interval = poll_interval
        self.event_queue = InputQueue()
        self._closed = False

        for gpio_input in self.gpio_inputs:
            gpio_input.bind(self.event_queue.push)

    def read_action(self) -> InputAction:
        if self._closed:
            raise RuntimeError("CompositeInput is closed.")

        print("Command: ", end="", flush=True)

        while True:
            gpio_action = self.event_queue.try_read_action()

            if gpio_action is not None:
                print()
                return gpio_action

            terminal_action = self.terminal_input.poll_action(
                timeout=self.poll_interval,
            )

            if terminal_action is not None:
                return terminal_action

    def close(self) -> None:
        if self._closed:
            return

        for gpio_input in self.gpio_inputs:
            gpio_input.close()

        self._closed = True