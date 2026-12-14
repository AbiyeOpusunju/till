
while True:
    answer = input("Enter a number(or done to quit) ")
    if answer.isdigit():
        print(f"WHEN DOUBLED ITS VALUE IS {int(answer) * 2}")

    elif answer == "done":
        break
    else:
        print("wrong value written")

print("Bye love!")
