from random import randint

DISTANCE: int = 100
walked: int = 0

for _ in range(DISTANCE):
    choise = randint(0,2)
    match choise:
        case 0:
            walked -= 1
        case 1:
            walked += 0
        case 2:
            walked += 1