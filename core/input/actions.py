from enum import Enum, auto


class InputAction(Enum):
    # Ortak navigasyon action'ları
    NEXT = auto()
    PREVIOUS = auto()
    SELECT = auto()
    BACK = auto()

    # Ana menü action'ları
    CONTINUE_READING = auto()
    OPEN_MANGA = auto()
    OPEN_BOOKS = auto()
    EXIT_APP = auto()

    # Reader action'ları
    NEXT_PAGE = auto()
    PREVIOUS_PAGE = auto()
    CYCLE_RENDER_MODE = auto()

    RENDER_DEFAULT = auto()
    RENDER_FITTED = auto()
    RENDER_100 = auto()
    RENDER_150 = auto()
    RENDER_200 = auto()

    QUIT = auto()
    UNKNOWN = auto()