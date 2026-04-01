class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    def get_info(self):
        return f'{self.name} ({self.email})'

class save_file:
    def save_to_file(self, filename):
        with open(filename, 'w') as f:
            f.write(self.get_info())

class send_hi_email:
    def send_welcome_email(self):
        print(f'Sending email to {self.email}...')

user = User('Ivan', 'ivan@example.com')
repo = save_file()
mailer = send_hi_email()

repo.save(user, 'user.txt')
mailer.send_hi_email(user)