class UserService:
    def login(self, username, password):
        if not username or not password:
            return False
        return True
