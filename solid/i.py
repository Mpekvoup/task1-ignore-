from abc import ABC, abstractmethod

class Workable(ABC):
    @abstractmethod
    def work(self): ...
    
class Eatable(ABC):
    @abstractmethod
    def eat(self): ...

class Sleepable(ABC):
    @abstractmethod
    def sleep(self): ...

class Human(Workable, Eatable, Sleepable):
    def work(self):
        return 'Работаю'
    def eat(self):
        return 'Кушаю'
    def sleep(self):
        return 'Сплю'

class Robot(Workable):
    def work(self):
        return 'Работаю'



