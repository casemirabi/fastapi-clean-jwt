class UserModel:
    """
    Modelo simples para representar um usuário.
    Neste exemplo, ele simula o usuário que viria do banco.
    """

    def __init__(self, id: int, email: str, password: str):
        self.id = id
        self.email = email
        self.password = password