from typing import Any
from models import Change, ChangeType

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

def _diff_arrays():
    pass

def _diff_objects(old, new, path, changes):
    for k in old.keys() | new.keys():
        old_val = old.get(k, _MISSING)
        new_val = new.get(k, _MISSING)

        val_path = f"{path}.{k}"

        _diff_value(old_val, new_val, val_path, changes)


# This is the core diff_value function 
def _diff_value(old, new, path, changes):

    # checking if old and new are missing or if there is no data
    old_missing = (old is _MISSING) or (old is _NO_DATA)
    new_missing = (new is _MISSING) or (new is _NO_DATA)

    # if both are not there then we just return
    if old_missing and new_missing:
        return

    # if old is not there and new is there it means that something was added
    if old_missing and not new_missing:

        # build an ADDED Change and append it to `changes`
        c = Change(
            path=path,
            change_type = ChangeType.ADDED,
            new_type = _json_type(new),
            new_value = new
        )

        changes.append(c)
        return

    # if new is missing and old is present it means that something has been removed
    if new_missing and not old_missing:

        # build a REMOVED Change and append it to `changes`
        c = Change(
            path=path,
            change_type = ChangeType.REMOVED,
            old_type = _json_type(old),
            old_value = old
        )

        changes.append(c)
        return

    # both present from here on
    old_type = _json_type(old)
    new_type = _json_type(new)

    # if both are present then it means that the type changed and nothing else
    if old_type != new_type:

        # build a TYPE_CHANGED Change and append it to `changes`
        c = Change(
            path=path,
            change_type = ChangeType.TYPE_CHANGED,
            new_type = new_type,
            new_value = new,
            old_type = old_type,
            old_value = old
        )

        changes.append(c)
        return

    # same type - recurse for object/array, do nothing for matching primitives
    if old_type == "object":
        # call an as-yet-unbuilt _diff_objects helper
        _diff_objects(old, new, path, changes)
    elif old_type == "array":
        # call an as-yet-unbuilt _diff_arrays helper
        _diff_arrays()