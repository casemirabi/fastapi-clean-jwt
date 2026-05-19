from fastapi import APIRouter

from app.schemas.auth_schema import LoginRequest

from app.controllers.auth_controller import AuthController

router = APIRouter()

auth_controller = AuthController()

@router.post("/login")
def login(data: LoginRequest):

    return auth_controller.login(data)