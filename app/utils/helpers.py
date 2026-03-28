from typing import Optional

def createSuccessResponse(success: bool, message: str, data=None):
    response = {
        "success": success,
        "message": message,
    }
    if data is not None: response["data"] = data
    return response


def createErrorResponse(success: bool, message: str, data= None):
    response = {
        "success": success,
        "message": message,
    }
    if data is not None: response["data"] = data
    return response

def getObjectDetails(instance, push_keys: dict = None, pop_keys: list = None):
    instance_details = instance.__dict__.copy()
    if pop_keys:
        for key in pop_keys:
            instance_details.pop(key, None)
    if push_keys:
        instance_details.update(push_keys)
    return instance_details
