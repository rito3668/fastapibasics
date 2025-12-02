from fastapi import APIRouter
import platform

router = APIRouter()

@router.get("/os")
def get_os():
    return {
        "os":platform.system()
    }

@router.get("/python")
def get_python_version():
    return {
        "python_version":platform.python_version()
    }