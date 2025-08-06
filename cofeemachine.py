#TODO:2.check that resources sufficient to make drink order
MENU = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "cost": 1.5
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": 2.5
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 3.0
    }
}
profit=0
resources ={
    "water": 300,
    "milk":200,
    "coffee":100,
}

def is_resource_sufficient(order_ingredients):
    #return true whrn order can be made, false if ingredients are not there
    for item in order_ingredients:
      if order_ingredients[item] >= resources[item]:
        print("sorry there is not enough {item}")
        return False
    return True

#return the total
def process_coins():
   print("Please insert coins")
   total = int(input("how many quater?: ")) *0.25
   total += int(input("how many dimes?: ")) *0.1
   total += int(input("how many nickles?: ")) *0.05
   total += int(input("how many pennies?: ")) *0.01
   return total


def is_transaction_successful(money_received, drink_cost):
   #return true when the payment is acceopted or false  if the mponey is insuffic ient
    if money_received >= drink_cost:
        change= round(money_received-drink_cost, 2)
        print("Here is ${change} in change.")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False

def make_coffee(drink_name, order_ingredients):
   #deduct the required ingredients from the resources
    for item in order_ingredients:
        resources[item]-= order_ingredients[item]
    print(f"Here is your{drink_name}. Enjoy!!!")




is_on=True
while True:
    choice =input("What would you like? (expresso/latte/cappuccino):")
    if choice =="off":
        is_on=False
    elif choice=="report":
      print(f"Water: {resources['water']}ml")
      print("Milk: {resources['milk']}ml")
      print("Coffee:{resources['coffee']}g")
      print("Money: ${profit}")
    else:
       drink=MENU[choice]
       if is_resource_sufficient(drink["ingredients"]):
          payment =process_coins()
          if is_transaction_successful(payment, drink["cost"]):
             make_coffee(choice, drink["ingredients"])
             

