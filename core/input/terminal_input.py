import select
import sys

from core.input.actions import InputAction
from core.input.base import BaseInput


class TerminalInput(BaseInput):
    COMMAND_MAP = {
        "n": InputAction.NEXT_PAGE,
        "p": InputAction.PREVIOUS_PAGE,
        "m": InputAction.CYCLE_RENDER_MODE,
        "r": InputAction.RENDER_DEFAULT,
        "rf": InputAction.RENDER_FITTED,
        "r100": InputAction.RENDER_100,
        "r150": InputAction.RENDER_150,
        "r200": InputAction.RENDER_200,
        "q": InputAction.QUIT,
    }

    def read_action(self) -> InputAction:
        command = input("Command: ").strip().lower()
        return self.parse_command(command)

    def poll_action(self, timeout: float = 0.1) -> InputAction | None:
        readable, _, _ = select.select(
            [sys.stdin],
            [],
            [],
            timeout,
        )

        if not readable:
            return None

        command = sys.stdin.readline()

        if command == "":
            return InputAction.QUIT

        return self.parse_command(command)

    @classmethod
    def parse_command(cls, command: str) -> InputAction:
        normalized_command = command.strip().lower()
        return cls.COMMAND_MAP.get(
            normalized_command,
            InputAction.UNKNOWN,
        )