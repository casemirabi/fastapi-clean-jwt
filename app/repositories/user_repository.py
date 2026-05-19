from passlib.context import CryptContext

from app.models.user_model import UserModel


password_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


class UserRepository:
    """
    Simula o acesso ao banco de dados.
    """

    def find_by_email(self, email: str):
        fake_user = UserModel(
            id=1,
            email="admin@email.com",
            password=password_context.hash("123456")
        )

        if fake_user.email == email:
            return fake_user

        return None