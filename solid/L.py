class Animal:
    def move(self):
        return 'Я двигаюсь'

class FlyingBird(Animal):
    def fly(self):
        return 'Я лечу!'
    def move(self):
        return self.fly()

class Sparrow(FlyingBird):
    def fly(self):
        return 'Я летаю!'

class Penguin(Animal):
    def move(self):
        return 'Я хожу!'

def make_animal_move(animal: Animal):
    print(animal.move())