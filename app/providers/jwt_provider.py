from jose import jwt
from datetime import datetime, timedelta

from app.core.settings import settings


class JWTProvider:
    """
    Provider responsável por gerar o token JWT.
    """

    def generate_token(self, user_id: int) -> str:
        # Define os dados internos do token
        payload = {
            "sub": str(user_id),
            "exp": datetime.utcnow() + timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
            )
        }

        # Gera e assina o token
        token = jwt.encode(
            payload,
            settings.JWT_SECRET,
            algorithm=settings.JWT_ALGORITHM
        )

        return token