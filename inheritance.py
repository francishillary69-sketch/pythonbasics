#Child class/Sub class/Derived class

class Animal:

    is_mammal = True

    def sound(self):
        print("Animal is making a sound")

print()

class Cat(Animal):
    has_fur = True

    def sleep(self):
        print("Cat is sleeping")


class Cow(Cat):
    has_horns = True

MyCow = Cow()

MyCat = Cat()





