from datetime import datetime


class Dog:
    def __init__(self, name, dob, greeting="Woof"):
        self.name = name
        self.dob: datetime = datetime.strptime(dob, "%d/%m/%Y")
        self.greeting = greeting

    def __str__(self):
        return f'{self.name} is a good dog, aged {self.get_age()}'

    def say_hi(self):
        return f'{self.name} says {self.greeting}'

    def get_age(self):
        return (datetime.today() - self.dob).days

n = Dog('Neo', "1/1/2022")
m = Dog('Mitzi', "1/1/2019", "Yap")
p = Dog('Pixel', "1/1/2020")

print(n)

print(n.say_hi())
print(m.say_hi())
print(p.say_hi())

print(p.get_age())