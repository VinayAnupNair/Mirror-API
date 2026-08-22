from typing import Any

# this is a sentinel object, it is used to check if something is present or absent in the json responses
# using get works but we will not be able to differetiate between absent and present but null, because both return None
# the fix is this sentinal object that _MISSING that will return _MISSING when truly absent and None if it's present but has None as the value

_MISSING = object()
# creating a second sentinal to check if an array is trule empty
_NO_DATA = object()

# creating a function to standardize python's types to jaon's types. since the tool will compare json responses, this layer is critical
def _json_type(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int) or isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    else:
        return "unknown"