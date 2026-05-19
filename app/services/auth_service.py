from fastapi import HTTPException

from passlib.context import CryptContext

from app.repositories.user_repository import UserRepository
from app.providers.jwt_provider import JWTProvider

password_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

class AuthService:
    def __init__(self):
        self.user_repository = UserRepository()
        self.jwt_privoder = JWTProvider()
        
    def authenticate_user(self, email: str, password: str):
        #   Busca o usuário
        user = self.user_repository.find_by_email(email)
        
        #   Valida a senha
        password_valid = password_context.verify(
            password,
            user.password
        )
                
        if not password_valid:
            raise HTTPException(
                status_code = 401,
                detail = "Credenciais inválidas"
            )
            
        token = self.jwt_privoder.generate_token(user.id)
        
        return {
            "acess_token" : token
        }