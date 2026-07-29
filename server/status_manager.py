last_report = None


def save_report(report):
    global last_report
    last_report = report
    
def get_last_report():
    return last_report
