from typing import List, Any

import atexit
import json
import logging
import logging.config
import logging.handlers
import pathlib

class ConvertError(Exception):
    def __init__(self, message, errors):
        super().__init__(message)

        self.errors = errors

def conv_list(_list: List[Any], dtype: type = int) -> List[type | Any]:
    try:
        return list(map(dtype, _list))
    except ValueError:
        raise ConvertError('Cannot convert list datatype')

def float_list(_list: List[Any]) -> List[float | Any]:
    return conv_list(_list, float)

# ------------
# LOGGER SETUP:

from mylogger import (
    logger
)

def setup_logger(logtype: str = 'normal'):
    global logger
    config_file = pathlib.Path("config/1-stderr-file.json")
    
    if logtype.upper() == 'JSON':
        config_file = pathlib.Path("config/2-stderr-json-file.json")
    
    with open(config_file) as f_in:
        config = json.load(f_in)

    logging.config.dictConfig(config)

"""
Logger example for usage:
---

setup_logger()

logger.debug("debug message", extra={"x": "hello"})
logger.info("info message")
logger.warning("warning message")
logger.error("error message")
logger.critical("critical message")

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("exception message")
"""