from core.controller.reader_actions import (
    DispatchResult,
    ReaderActionDispatcher,
)
from core.input.base import BaseInput
from core.input.factory import build_reader_input
from core.logging_config import get_logger
from core.session import ReaderSession


logger = get_logger(__name__)


def open_reader(
    category,
    filename,
    display=None,
    input_source: BaseInput | None = None,
):
    try:
        logger.info(
            "Opening reader session for %s/%s.",
            category,
            filename,
        )
        session = ReaderSession(
            category,
            filename,
            display=display,
        )
    except ValueError as exc:
        logger.warning(
            "Cannot open reader for %s/%s: %s",
            category,
            filename,
            exc,
        )
        print(f"Cannot open reader: {exc}")
        return
    except Exception:
        logger.exception(
            "Unexpected error while opening reader for %s/%s.",
            category,
            filename,
        )
        print("Cannot open reader: unexpected error.")
        return

    if input_source is None:
        try:
            input_source = build_reader_input()
        except ValueError as exc:
            logger.warning(
                "Input backend initialization failed: %s",
                exc,
            )
            print(f"Input initialization failed: {exc}")
            return
        except Exception:
            logger.exception(
                "Unexpected input backend initialization failure."
            )
            print("Input initialization failed.")
            return

    dispatcher = ReaderActionDispatcher(session)

    session.show_opening_message()
    logger.info(
        "Reader session started for %s/%s.",
        category,
        filename,
    )

    session.render_selected_mode()

    try:
        while True:
            session.show_status()
            action = input_source.read_action()

            logger.debug(
                "Reader action received for %s/%s: %s",
                category,
                filename,
                action.name,
            )

            result = dispatcher.dispatch(action)

            if result == DispatchResult.EXIT_READER:
                logger.info(
                    "Reader session closed for %s/%s.",
                    category,
                    filename,
                )
                break

            if result == DispatchResult.UNKNOWN_ACTION:
                logger.warning(
                    "Invalid reader action for %s/%s: %s",
                    category,
                    filename,
                    action.name,
                )
                print("Invalid command.")

    finally:
        close = getattr(input_source, "close", None)

        if callable(close):
            close()