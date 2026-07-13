from pydantic import BaseModel
from datetime import datetime
from typing import Any


class inforstudent(BaseModel):
    name: str
    price: float


def ResponseAPI(
    statuscode: str,
    message: str,
    data: Any,
    error: None,
    path: str=""):
    return {
        "statuscode": statuscode,
        "message": message,
        "data": data,
        "error": error,
        "path": path,
        "timestamp": datetime.now().isoformat()
    }



