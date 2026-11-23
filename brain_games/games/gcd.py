import math
from random import randint

RULE = "Find the greatest common divisor of given numbers."


def game_logic():
    number1 = randint(1, 100)
    number2 = randint(1, 100)

    current_value = f"{number1} {number2}"
    correct_value = math.gcd(number1, number2)

    return current_value, correct_value
