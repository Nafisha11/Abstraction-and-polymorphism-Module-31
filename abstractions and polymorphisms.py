'''activity 1'''
from abc import ABC, abstractmethod
class Absclass(ABC):
    def print(self,x):
        print('passed value: ', x)
    @abstractmethod
    def task(self):
        print('we are inside Absclass task')
class test_class(Absclass):
    def task(self):
        print('we are inside test_class task')
test_obj=test_class()
test_obj.task()
test_obj.print(100)
'''activity 3'''
class Bangladesh():
    def capital(self):
        print('Dhaka is the capital of Bangladesh')
    def language(self):
        print('Bangla is our mother tongue')
    def type(self):
        print('Bangladesh is a developping country')
class Italy():
    def capital(self):
        print('Rome is the capital of Italy')
    def language(self):
        print('Italian is their mother tongue')
    def type(self):
        print('Italy is a developped country')
obj_bd=Bangladesh()
obj_ita=Italy()
for country in (obj_ita,obj_bd):
    country.capital()
    country.type()
    country.language()
'''activity 2'''
from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print('I can walk & run')
class snake(animal):
    def move(self):
        print('I can crawl')
class dog(animal):
    def move(self):
        print('I can bark')
class lion(animal):
    def move(self):
        print('I can roar')
r=human(); r.move()
k=snake(); k.move()
r=dog(); r.move()
k=lion(); k.move()