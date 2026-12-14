menu = {"Jollof Rice": 1250, "Fried Plantain": 400, "Suya": 875, "Pepper Soup": 950, "Chapman": 395}

number = 1
for food, price in menu.items():
    price_pounds = price / 100
    print(f"{number}. {food} - £{price_pounds:.2f}")
    number += 1

