from core.input.actions import InputAction
from core.input.event_queue import InputQueue


def test_push_and_read_action():
    queue = InputQueue()

    queue.push(InputAction.NEXT_PAGE)

    assert queue.read_action() == InputAction.NEXT_PAGE


def test_fifo_order():
    queue = InputQueue()

    queue.push(InputAction.NEXT_PAGE)
    queue.push(InputAction.PREVIOUS_PAGE)
    queue.push(InputAction.QUIT)

    assert queue.read_action() == InputAction.NEXT_PAGE
    assert queue.read_action() == InputAction.PREVIOUS_PAGE
    assert queue.read_action() == InputAction.QUIT
    
def test_try_read_action_returns_none_when_empty():
    queue = InputQueue()

    assert queue.try_read_action() is None


def test_try_read_action_returns_pending_action():
    queue = InputQueue()
    queue.push(InputAction.NEXT_PAGE)

    assert queue.try_read_action() == InputAction.NEXT_PAGE
    assert queue.try_read_action() is None