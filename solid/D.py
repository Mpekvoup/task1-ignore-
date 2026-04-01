from abc import ABC,abstractmethod

class Database(ABC):
    @abstractmethod
    def save(self, data):
        pass

class MySQLDatabase(Database):
    def save(self, data):
        print(f'Saving to MySQL: {data}')

class PostgresDatabase(Database):
    def save(self, data):
        print(f'Saving to Postgres: {data}')

class UserService:
    def __init__(self, db: Database):
        self.db = db

    def create_user(self, name):
        self.db.save(name)