from random import choice

from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
my_mechine=MoneyMachine()
coffee=CoffeeMaker()
menu=Menu()
on=True


while on:
    options=menu.get_items()
    choice=input(f"what would you like to have({options}):")
    if choice=="off":
        on=False
    elif choice=="report":
        coffee.report()
        my_mechine.report()
    else:
        drink=menu.find_drink(choice)
        print(drink)
        if coffee.is_resource_sufficient(drink):
            # attribute associated with drink object
           if my_mechine.make_payment(drink.cost):
               coffee.make_coffee(drink)






