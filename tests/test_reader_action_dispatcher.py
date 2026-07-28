from unittest.mock import Mock

import pytest

from core.controller.reader_actions import (
    DispatchResult,
    ReaderActionDispatcher,
)
from core.input.actions import InputAction


@pytest.fixture
def session():
    return Mock()


@pytest.fixture
def dispatcher(session):
    return ReaderActionDispatcher(session)


def test_next_page(dispatcher, session):
    result = dispatcher.dispatch(InputAction.NEXT_PAGE)

    session.next_page.assert_called_once_with(auto_render=True)
    assert result == DispatchResult.CONTINUE


def test_previous_page(dispatcher, session):
    result = dispatcher.dispatch(InputAction.PREVIOUS_PAGE)

    session.prev_page.assert_called_once_with(auto_render=True)
    assert result == DispatchResult.CONTINUE


def test_cycle_render_mode(dispatcher, session):
    result = dispatcher.dispatch(InputAction.CYCLE_RENDER_MODE)

    session.handle_render_command.assert_called_once_with("m")
    assert result == DispatchResult.CONTINUE


@pytest.mark.parametrize(
    ("action", "command"),
    [
        (InputAction.RENDER_DEFAULT, "r"),
        (InputAction.RENDER_FITTED, "rf"),
        (InputAction.RENDER_100, "r100"),
        (InputAction.RENDER_150, "r150"),
        (InputAction.RENDER_200, "r200"),
    ],
)
def test_render_actions(dispatcher, session, action, command):
    result = dispatcher.dispatch(action)

    session.handle_render_command.assert_called_once_with(command)
    assert result == DispatchResult.CONTINUE


def test_quit(dispatcher, session):
    result = dispatcher.dispatch(InputAction.QUIT)

    session.save_and_quit.assert_called_once_with()
    assert result == DispatchResult.EXIT_READER


@pytest.mark.parametrize(
    "action",
    [
        InputAction.UNKNOWN,
        InputAction.CONTINUE_READING,
        InputAction.OPEN_MANGA,
        InputAction.OPEN_BOOKS,
        InputAction.EXIT_APP,
        InputAction.NEXT,
        InputAction.PREVIOUS,
        InputAction.SELECT,
        InputAction.BACK,
    ],
)
def test_unknown_reader_actions(dispatcher, session, action):
    result = dispatcher.dispatch(action)

    assert result == DispatchResult.UNKNOWN_ACTION
    session.next_page.assert_not_called()
    session.prev_page.assert_not_called()
    session.handle_render_command.assert_not_called()
    session.save_and_quit.assert_not_called()