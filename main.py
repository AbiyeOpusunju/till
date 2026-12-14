
dish = "Jollof Rice"
price_pence = 1250
price_pounds = price_pence / 100
print(f"{dish} - £{price_pounds:.2f}")

dishes = ["Jollof rice", "Fried plantain","Suya","Pepper Soup", "Chapman"]
print(dishes[2])

for food in dishes:
    print(food)

number = 1
for food in dishes:
    print(f"{number}. {food}")
    number += 1