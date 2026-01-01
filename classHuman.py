'''
Реализуйте класс «Человек».
Необходимо хранить в
полях класса: ФИО, дату рождения, контактный телефон,
город, страну, домашний адрес.
Реализуйте методы класса
для ввода данных, вывода данных, реализуйте доступ к
отдельным полям через методы класса.
'''
class Human:
    def __init__(self, fio:str, date_of_birth:str, contact_number:str, city:str, country:str, adress:str) -> None:
        self.fio = fio
        self.date_of_birth = date_of_birth
        self.contact_number = contact_number
        self.city = city
        self.country = country
        self.adress = adress
        print(f'Вызван конструктор')

    def print(self) -> None:
        print(f'ФИО {self.fio}')
        print(f'дата рождения {self.date_of_birth}')
        print(f' контактный телефон {self.contact_number}')
        print(f'город {self.city}')
        print(f'страна {self.country}')
        print(f' домашний адрес {self.adress }')

    def input(self) -> None:
        self.fio = input('Введите ФИО: ')
        self.date_of_birth = input('Введите дату рождения: ')
        self.contact_number = input('Введите контактный телефон: ')
        self.city = input('Введите название города: ')
        self.country = input('Введите название страны: ')
        self.adress = input('Введите адрес: ')

        # Сеттер изменяет одно значение атрибута (переменной)
    def setfio(self, ffio:str) -> None:
         self.fio = ffio
         print('ФИО изменено')

    def setnumber(self, nnumber:str) -> None:
         self.contact_number = nnumber
         print('Телефон изменен')

        # Геттер возвращает значение атрибута (переменной)
    def getfio(self)  -> str:
        return self.fio

    def getnumber(self) -> str:
        return self.contact_number

objHuman = Human('Иванов Иван Иванович', '01.01.2001', '+79998887766', 'Калининград', 'Россия', 'улица Ленина')
objHuman.print()
#objhuman.input()
#objHuman.print()
objHuman.setfio('Петров Петр Петрович')
print(objHuman.getfio())
objHuman.setnumber('+70009998877')
print(objHuman.getnumber())


print()

'''
Принципы ООП:
- инкапсуляция - сокрытие данных и доступ к данным/методам через объекты
- полиморфизм - возможность решить задачу несколькими функциями
- наследование - возможность программного кода иметь доступ к родительскому классу
- абстракция


Создайте класс «Город».
 Необходимо хранить в полях класса: название города, название региона, название
страны, количество жителей в городе, почтовый индекс
города, телефонный код города.
Реализуйте методыкласса
для ввода данных, вывода данных, реализуйте доступ к
отдельным полям через методы класса.
'''
class City:
    def __init__(self, nameOfCity, nameOfRegion, nameOfCountry, population, mailIndex, phoneCode):
        # атрибут(переменная) класса = параметр
        self.nameOfCity = nameOfCity
        self.nameOfRegion = nameOfRegion
        self.nameOfCountry = nameOfCountry
        self.population = population
        self.mailIndex = mailIndex
        self.phoneCode = phoneCode
        print(f'Вызван конструктор')

    def print(self):
        print(f'Название города {self.nameOfCity}')
        print(f'Название региона {self.nameOfRegion}')
        print(f'Название страны {self.nameOfCountry}')
        print(f'Количество жителей в городе {self.population}')
        print(f'Почтовый индекс города {self.mailIndex}')
        print(f'Телефонный код города {self.phoneCode}')

    def input(self):
        self.nameOfCity = input('Введите название города: ')
        self.nameOfRegion = input('Введите название региона: ')
        self.nameOfCountry = input('Введите название страны: ')
        self.population = int(input('Введите количество жителей: '))
        self.mailIndex = int(input('Введите почтовый индекс: '))
        self.phoneCode = int(input('Введите телефонный код: '))

#Сеттер изменяет одно значение атрибута (переменной)
    def setpopulation(self, ppopulation):
        self.population = ppopulation
        print('Количество населения изменено')
#Геттер возвращает значение атрибута (переменной)
    def getpopulation(self):
        return self.population


objNameCity = City('Калининград', 'Калининградская область', 'Россия', 600000, 236506, 4012)
#вызов метода print(self)
#syntax: назв_объекта.назв_метода(параметры)
objNameCity.print() #вывод инфы об объекте

#objNameCity.input() #ввод инфы об объекте
#objNameCity.print()

objNameCity.setpopulation(700000)
print(objNameCity.getpopulation())

