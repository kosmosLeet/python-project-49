from random import randint


RULE = 'Answer "yes" if given number is prime. Otherwise answer "no".'


def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False

    return True


def game_logic():
    number = randint(1, 100)
    correct_value = "yes" if is_prime(number) else "no"

    return number, correct_value