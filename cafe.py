# cafe management system
coffee_menu = {
    "espresso s": 400,
    "espresso m": 500,
    "espresso l": 550,
    "cappuccino s": 450,
    "cappuccino m": 550,
    "cappuccino l": 600,
    "latte s": 500,
    "latte m": 600,
    "latte l": 650,
    "mocha s": 550,
    "mocha m": 650,
    "mocha l": 700,
    "americano s": 350,
    "americano m": 450,
    "americano l": 500,
    "macchiato s": 450,
    "macchiato m": 550,
    "macchiato l": 600,
    "flat white s": 500,
    "flat white m": 600,
    "flat white l": 650,
}

tea_menu = {
    "black tea s": 300,
    "black tea m": 400,
    "black tea l": 450,
    "green tea s": 350,
    "green tea m": 450,
    "green tea l": 500,
    "herbal tea s": 350,
    "herbal tea m": 450,
    "herbal tea l": 500,
    "cardamom tea s": 400,
    "cardamom tea m": 500,
    "cardamom tea l": 550,
}

pastry_menu = {
    "croissant": 400,
    "danish": 250,
    "muffin": 300,
    "scone": 220,
    "brownie": 280,
}

cake_menu = {
    "cheesecake": 400,
    "chocolate cake": 450,
    "red velvet cake": 500,
    "carrot cake": 480,
    "black forest cake": 520,
}

smoothie_menu = {
    "banana smoothie": 350,
    "strawberry smoothie": 400,
    "mango smoothie": 450,
    "mixed berry smoothie": 500,
    "tropical smoothie": 550,
    "chocolate smoothie": 600,
}

shake_menu = {
    "chocolate shake": 400,
    "vanilla shake": 350,
    "strawberry shake": 380,
    "mango shake": 420,
    "mixed berry shake": 450,
    "oreo shake": 500,
}
juice_menu = {
    "orange juice": 300,
    "apple juice": 350,
    "grape juice": 400,
    "pineapple juice": 450,
    "mixed fruit juice": 500,
}

wraps_menu = {
    "chicken wrap": 600,
    "beef wrap": 650,
    "vegetable wrap": 550,
    "falafel wrap": 500,
    "tuna wrap": 700,
    "shawarma wrap": 750,
    "bbq chicken wrap": 800,
    "caesar chicken wrap": 850,
    "spicy beef wrap": 900,
}

sandwich_menu = {
    "club sandwich": 700,
    "chicken sandwich": 600,
    "veggie sandwich": 500,
    "tuna sandwich": 650,
    "egg sandwich": 400,
    "grilled cheese sandwich": 550,
    "ham sandwich": 600,
}

icecream_menu = {
    "vanilla ice cream": 300,
    "chocolate ice cream": 350,
    "strawberry ice cream": 400,
    "mango ice cream": 450,
    "cookies and cream ice cream": 500,
    "mint chocolate chip ice cream": 550,
    "pistachio ice cream": 600,
    "butter pecan ice cream": 650,
    "rocky road ice cream": 700,
    "coffee ice cream": 750,
    "cookie dough ice cream": 800,
    "salted caramel ice cream": 850,
    "snickers ice cream": 900,
    "brownie batter ice cream": 950,
    "kit kat ice cream": 1000,
    "m&m's ice cream": 1050,
    "peanut butter cup ice cream": 1100,
    "dairy milk ice cream": 1150,
    "ferrero rocher ice cream": 1200,
}

pizza_menu = {
    "margherita pizza": 800,
    "pepperoni pizza": 900,
    "bbq chicken pizza": 1000,
    "veggie pizza": 850,
    "hawaiian pizza": 950,
    "meat lovers pizza": 1100,
    "four cheese pizza": 1050,
    "buffalo chicken pizza": 1150,
    "supreme pizza": 1200,
    "lazaniya": 1300,
    "crown crust pizza": 1250,
    "chicken fajita pizza": 1350,
}

pasta_menu = {
    "spaghetti bolognese": 900,
    "fettuccine alfredo": 950,
    "penne arrabbiata": 850,
    "lasagna": 1000,
    "ravioli": 950,
    "carbonara": 900,
    "pesto pasta": 850,
    "alfredo pasta": 950,
}

burger_menu = {
    "classic burger": 700,
    "cheese burger": 750,
    "bacon burger": 800,
    "veggie burger": 650,
    "chicken burger": 720,
    "big beng burger": 900,
    "bbq burger": 850,
    "mushroom swiss burger": 800,
    "double patty burger": 950,
    "spicy chicken burger": 780,
    "fish burger": 700,
    "turkey burger": 750,
    "lamb burger": 850,
    "black bean burger": 680,
    "jalapeno burger": 800,
    "avocado burger": 820,
    "beef smash burger": 900,
    "triple decker burger": 1000,
    "breakfast burger": 750,
    "bbq bacon burger": 880,
}

drink_menu = {
    "cola": 200,
    "lemonade": 250,
    "iced tea": 220,
    "sparkling water": 300,
}



def display_menu():

    print("\n--- Coffee Menu ---")
    
    for item , price in coffee_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Tea Menu ---")
    
    for item , price in tea_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Pastry Menu ---")
    
    for item , price in pastry_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Cake Menu ---")
 
    for item , price in cake_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Smoothie Menu ---")
 
    for item , price in smoothie_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Shake Menu ---")

    for item , price in shake_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Juice Menu ---")

    for item , price in juice_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Ice creame Menu ---")

    for item , price in icecream_menu.items():
        print(f"{item}: {price}PKR")
    print("\n--- Wraps Menu ---")

    for item , price in wraps_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Sandwich Menu ---")

    for item , price in sandwich_menu.items():
        print(f"{item}: {price} PKR")   
    print("\n--- Pizza Menu ---")

    for item , price in pizza_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Pasta Menu ---")

    for item , price in pasta_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Burger Menu ---")

    for item , price in burger_menu.items():
        print(f"{item}: {price} PKR")
    print("\n--- Drink Menu ---")

    for item , price in drink_menu.items():
        print(f"{item}: {price} PKR")


def take_order():
    order = {}
    while True:
        coffee_items = input("\n\n\nEnter the items you want to order from coffee menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if coffee_items == '.':
            break
        for item in coffee_items.split(','):
            item = item.strip().lower()
            if item in coffee_menu: 
                order[item] = coffee_menu[item]
            else:
                print(f"{item} is not available in the coffee menu.")
    while True:
        tea_items = input("Enter the items you want to order from tea menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if tea_items == '.':
            break
        for item in tea_items.split(','):
            item = item.strip().lower()
            if item in tea_menu:
                order[item] = tea_menu[item]
            else:
                print(f"{item} is not available in the tea menu.")
    while True:
        pastry_items = input("Enter the items you want to order from pastry menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if pastry_items  == '.':
            break
        for item in pastry_items.split(','):
            item = item.strip().lower() 
            if item in pastry_menu:
                order[item] = pastry_menu[item]
            else:
                print(f"{item} is not available in the pastry menu.")
    while True:
        cake_items= input("Enter the items you want to order from cake menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if cake_items == '.':
            break
        for item in cake_items.split(','):
            item = item.strip().lower()
            if item in cake_menu:
                order[item] = cake_menu[item]
            else:
                print(f"{item} is not available in the cake menu.")
    while True:
        smoothie_items = input("Enter the items you want to order from smoothie menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if smoothie_items == '.':
            break
        for item in smoothie_items.split(','):
            item = item.strip().lower()
            if item in smoothie_menu:
                order[item] = smoothie_menu[item]
            else:
                print(f"{item} is not available in the smoothie menu.")
    while True:
        shake_items = input("Enter the items you want to order from shake menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if shake_items == '.':
            break
        for item in shake_items.split(','):
            item = item.strip().lower()
            if item in shake_menu:
                order[item] = shake_menu[item]
            else:
                print(f"{item} is not available in the shake menu.")
    while True:
        juice_items = input("Enter the items you want to order from juice menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if juice_items == '.':
            break
        for item in juice_items.split(','):
            item = item.strip().lower()
            if item in juice_menu:
                order[item] = juice_menu[item]
            else:
                print(f"{item} is not available in the juice menu.")
    while True:
        wraps_items = input("Enter the items you want to order from wraps menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if wraps_items == '.':
            break
        for item in wraps_items.split(','):
            item = item.strip().lower()
            if item in wraps_menu:
                order[item] = wraps_menu[item]
            else:
                print(f"{item} is not available in the wraps menu.")

    while True:
        sandwich_items = input("Enter the items you want to order from sandwich menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if sandwich_items == '.':
            break
        for item in sandwich_items.split(','):
            item = item.strip().lower()
            if item in sandwich_menu:
                order[item] = sandwich_menu[item]
            else:
                print(f"{item} is not available in the sandwich menu.")
    while True:
        pizza_items = input("Enter the items you want to order from pizza menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if pizza_items == '.':
            break
        for item in pizza_items.split(','):
            item = item.strip().lower()
            if item in pizza_menu:
                order[item] = pizza_menu[item]
            else:
                print(f"{item} is not available in the pizza menu.")
    while True:
        pasta_items = input("Enter the items you want to order from pasta menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if pasta_items == '.':
            break
        for item in pasta_items.split(','):
            item = item.strip().lower()
            if item in pasta_menu:
                order[item] = pasta_menu[item]
            else:
                print(f"{item} is not available in the pasta menu.")
    while True:
        burger_items = input("Enter the items you want to order from burger menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if burger_items == '.':
            break
        for item in burger_items.split(','):
            item = item.strip().lower()
            if item in burger_menu:
                order[item] = burger_menu[item]
            else:
                print(f"{item} is not available in the burger menu.")
    while True:
        drink_items = input("Enter the items you want to order from drink menu (multiple items separated by commas) or type '.' to finish: ").lower()
        if drink_items == '.':
            break
        for item in drink_items.split(','):
            item = item.strip().lower()
            if item in drink_menu:
                order[item] = drink_menu[item]
            else:
                print(f"{item} is not available in the drink menu.")
        break
    return order

def generate_bill(order):
    total = sum(order.values())
    print("\n----- BILL -----")
    for item, price in order.items():
        print(f"{item}: {price} PKR")
    print(f"Total Amount: {total} PKR")
    print("----------------")

def cafe_system():
    print("Welcome to the LEGACY Cafe!")
    while True:
        print("\nMenu:")

        display_menu()
        order = take_order()
        if order:
            generate_bill(order)
        else:
            print("No items ordered.")
        another_order = input("Do you want to place another order? (yes/no): ").strip().lower()
        if another_order == 'yes':
            continue
        else:
            print("Thank you for visiting the cafe!")
            break
cafe_system()