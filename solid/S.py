class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def get_info(self):
        return f'{self.name} ({self.email})'


class UserRepository:
    def save(self, user: User, filename: str):
        with open(filename, 'w') as f:
            f.write(user.get_info())


class EmailService:
    def send_welcome(self, user: User):
        print(f'Sending email to {user.email}...')

