last_result = None


def is_state_changed(current_result):
    global last_result

    if last_result is None:
        last_result = current_result
        return True

    if (
        current_result["status"] != last_result["status"]
        or
        current_result["diagnosis"] != last_result["diagnosis"]
    ):

    return False
