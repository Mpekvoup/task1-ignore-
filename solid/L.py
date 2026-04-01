class Bird:
    def fly(self):
        return 'Я лечу!'

class Penguin(Bird):
    def fly(self):
        raise Exception('Пингвины не летают!')

def make_bird_fly(bird: Bird):
    print(bird.fly())  # Сломается для Penguin!



class Animal:
    def move(self):
        return 'ima moving'

class FlyingBird(Animal):
    def fly(self):
        return 'Flying'
    

class Sparrow(FlyingBird):
    def fly(self):
        return 'flyying'

class penguin(Animal):
    def move(self):
        return 'moving'

def make_animal_move(animal: Animal):
    if hasattr(animal, "fly") and callable(getattr(animal, "fly")):
        print(animal.fly())
    else:
        print(animal.move())

sparrow = Sparrow()
penguin = Penguin()

make_animal_move(sparrow)   
make_animal_move(penguin)