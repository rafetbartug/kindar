from enum import Enum, auto

from core.input.actions import InputAction
from core.logging_config import get_logger
from core.session import ReaderSession


logger = get_logger(__name__)


class DispatchResult(Enum):
    CONTINUE = auto()
    EXIT_READER = auto()
    UNKNOWN_ACTION = auto()


class ReaderActionDispatcher:
    def __init__(self, session: ReaderSession):
        self.session = session

    def dispatch(self, action: InputAction) -> DispatchResult:
        if action == InputAction.NEXT_PAGE:
            self.session.next_page(auto_render=True)
            return DispatchResult.CONTINUE

        if action == InputAction.PREVIOUS_PAGE:
            self.session.prev_page(auto_render=True)
            return DispatchResult.CONTINUE

        if action == InputAction.CYCLE_RENDER_MODE:
            self.session.handle_render_command("m")
            return DispatchResult.CONTINUE

        if action == InputAction.RENDER_DEFAULT:
            self.session.handle_render_command("r")
            return DispatchResult.CONTINUE

        if action == InputAction.RENDER_FITTED:
            self.session.handle_render_command("rf")
            return DispatchResult.CONTINUE

        if action == InputAction.RENDER_100:
            self.session.handle_render_command("r100")
            return DispatchResult.CONTINUE

        if action == InputAction.RENDER_150:
            self.session.handle_render_command("r150")
            return DispatchResult.CONTINUE

        if action == InputAction.RENDER_200:
            self.session.handle_render_command("r200")
            return DispatchResult.CONTINUE

        if action == InputAction.QUIT:
            self.session.save_and_quit()
            return DispatchResult.EXIT_READER

        logger.warning("Unknown reader action received: %s", action.name)
        return DispatchResult.UNKNOWN_ACTION