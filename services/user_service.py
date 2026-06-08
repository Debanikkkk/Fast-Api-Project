from repositories.user_repository import UserRepository

class UserService:
    def __init__(self):
        self.user_repository=UserRepository()
    def create_user(self, db, data):
        return self.user_repository.create_user(
            db, data.name, data.email
        )