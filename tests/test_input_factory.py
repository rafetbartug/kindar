import pytest

from core.input.factory import build_reader_input
from core.input.terminal_input import TerminalInput


def test_default_reader_input_is_terminal(monkeypatch):
    monkeypatch.delenv(
        "KINDAR_INPUT",
        raising=False,
    )

    input_source = build_reader_input()

    assert isinstance(input_source, TerminalInput)


def test_explicit_terminal_reader_input(monkeypatch):
    monkeypatch.setenv(
        "KINDAR_INPUT",
        "terminal",
    )

    input_source = build_reader_input()

    assert isinstance(input_source, TerminalInput)


def test_unknown_reader_input_backend(monkeypatch):
    monkeypatch.setenv(
        "KINDAR_INPUT",
        "invalid",
    )

    with pytest.raises(
        ValueError,
        match="Unknown input backend",
    ):
        build_reader_input()