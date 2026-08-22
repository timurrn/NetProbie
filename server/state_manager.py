last_result = None
last_state = None


def is_state_changed(current_result):
    global last_result

    # Report pertama
    if last_result is None:
        last_result = current_result
        return True

    # Jika status atau diagnosis berubah
    if (
        current_result["status"] != last_result["status"]
        or current_result["diagnosis"] != last_result["diagnosis"]
    ):
        last_result = current_result
        return True

    return False

def is_state_changed(report):

    global last_state

    current_state = report["status"]

    if current_state != last_state:

        last_state = current_state

        return True

    return False