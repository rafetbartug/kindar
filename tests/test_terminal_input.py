import pytest

from core.input.actions import InputAction
from core.input.terminal_input import TerminalInput


@pytest.mark.parametrize(
    ("command", "expected"),
    [
        ("n", InputAction.NEXT_PAGE),
        ("p", InputAction.PREVIOUS_PAGE),
        ("m", InputAction.CYCLE_RENDER_MODE),
        ("r", InputAction.RENDER_DEFAULT),
        ("rf", InputAction.RENDER_FITTED),
        ("r100", InputAction.RENDER_100),
        ("r150", InputAction.RENDER_150),
        ("r200", InputAction.RENDER_200),
        ("q", InputAction.QUIT),
    ],
)
def test_parse_known_commands(command, expected):
    assert TerminalInput.parse_command(command) == expected


@pytest.mark.parametrize(
    "command",
    [
        "",
        "invalid",
        "next",
        "pp",
        "123",
    ],
)
def test_parse_unknown_commands(command):
    assert TerminalInput.parse_command(command) == InputAction.UNKNOWN


def test_parse_command_normalizes_whitespace_and_case():
    assert TerminalInput.parse_command("  N  ") == InputAction.NEXT_PAGE
    assert TerminalInput.parse_command(" R150 ") == InputAction.RENDER_150