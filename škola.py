from random import randint

DISTANCE: int = 10
walked: int = 5



while walked > 0 and walked < 14:
    choice = randint(1, 2)
    if choice == 1:
        walked -= 1
    else:
        walked += 1

    output = "H"
    output += "." * (walked - 1)
    output += "P"
    output += "." * (DISTANCE - walked)
    output += "S"

    print(output)