from logger import (
    setup_logger,
    _logger
)

setup_logger()
_logger.debug("debug message", extra={"x": "hello"})
_logger.info("info message")
_logger.warning("warning message")
_logger.error("error message")
_logger.critical("critical message")
_logger.exception('EXCEPTION')