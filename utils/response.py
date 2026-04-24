import json
import json

def success(data, message=""):
    return json.dumps({
        "status": True,
        "message": message,
        "data": data
    })

def error(message="Error", status_code=400):
    return json.dumps({
        "status": False,
        "message": message,
        "code": status_code
    })