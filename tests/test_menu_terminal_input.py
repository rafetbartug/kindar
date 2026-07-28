import pytest

from core.input.actions import InputAction
from core.input.menu_terminal_input import MenuTerminalInput


@pytest.mark.parametrize(
    ("command", "expected"),
    [
        ("1", InputAction.CONTINUE_READING),
        ("2", InputAction.OPEN_MANGA),
        ("3", InputAction.OPEN_BOOKS),
        ("0", InputAction.EXIT_APP),
    ],
)
def test_parse_known_menu_commands(command, expected):
    assert MenuTerminalInput.parse_command(command) == expected


@pytest.mark.parametrize(
    "command",
    [
        "",
        "4",
        "-1",
        "continue",
        "books",
        "q",
    ],
)
def test_parse_unknown_menu_commands(command):
    assert MenuTerminalInput.parse_command(command) == InputAction.UNKNOWN


def test_parse_menu_command_normalizes_whitespace():
    assert (
        MenuTerminalInput.parse_command("  1  ")
        == InputAction.CONTINUE_READING
    )