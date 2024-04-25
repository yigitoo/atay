from typing import List, Any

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

