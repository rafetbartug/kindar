from core.input.actions import InputAction
from core.input.base import BaseInput


class MenuTerminalInput(BaseInput):
    COMMAND_MAP = {
        "1": InputAction.CONTINUE_READING,
        "2": InputAction.OPEN_MANGA,
        "3": InputAction.OPEN_BOOKS,
        "0": InputAction.EXIT_APP,
    }

    def read_action(self) -> InputAction:
        command = input("Choice: ").strip()
        return self.parse_command(command)

    @classmethod
    def parse_command(cls, command: str) -> InputAction:
        normalized_command = command.strip()
        return cls.COMMAND_MAP.get(
            normalized_command,
            InputAction.UNKNOWN,
        )