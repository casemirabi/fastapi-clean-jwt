from app.services.auth_service import AuthService


class AuthController:
    """
    Controller responsável por receber os dados da rota
    e encaminhar para a camada de serviço.
    """

    def __init__(self):
        # Inicializa o serviço de autenticação
        self.auth_service = AuthService()

    def login(self, data):
        # Envia os dados validados para a regra de negócio
        return self.auth_service.authenticate_user(
            data.email,
            data.password
        )