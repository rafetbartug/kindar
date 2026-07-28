import os

from core.input.base import BaseInput
from core.input.terminal_input import TerminalInput


def build_reader_input() -> BaseInput:
    backend = os.getenv(
        "KINDAR_INPUT",
        "terminal",
    ).strip().lower()

    if backend == "terminal":
        return TerminalInput()

    if backend == "gpio":
        # Lazy import: Mac tarafında gpiozero gerektirmez.
        from core.input.actions import InputAction
        from core.input.composite_input import CompositeInput
        from core.input.gpio_input import GPIOInput

        next_button = GPIOInput(
            pin=5,
            action=InputAction.NEXT_PAGE,
            pull_up=True,
            bounce_time=0.08,
        )

        return CompositeInput(
            terminal_input=TerminalInput(),
            gpio_inputs=[next_button],
        )

    raise ValueError(
        f"Unknown input backend: {backend}"
    )