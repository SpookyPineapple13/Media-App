class Profile:
    def __init__(self, user_id: int, username: str, email: str, password: str):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.password = password

        self.first_name = None
        self.last_name = None

    @staticmethod
    def check_username(username: str) -> bool:
        # Implement username validation logic here
        return len(username) >= 3  # Example: username must be at least 3 characters long

    @staticmethod
    def check_email(email: str) -> bool:
        # Implement email validation logic here
        return "@" in email and "." in email and "iolani.org" in email  # Example: simple check for email format

    @staticmethod
    def check_password(password: str) -> bool:
        # Implement password validation logic here
        return len(password) >= 8  # Example: password must be at least 8 characters long

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "password": self.password
        }