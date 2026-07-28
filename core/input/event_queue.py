from queue import Empty, Queue

from core.input.actions import InputAction


class InputQueue:
    def __init__(self):
        self._queue: Queue[InputAction] = Queue()

    def push(self, action: InputAction) -> None:
        self._queue.put(action)

    def read_action(self) -> InputAction:
        return self._queue.get()

    def try_read_action(self) -> InputAction | None:
        try:
            return self._queue.get_nowait()
        except Empty:
            return None