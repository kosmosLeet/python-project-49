import math
from random import randint

RULE = "What number is missing in the progression?"
PROGRESSION_LENGTH = 10


def generate_progression(start, step, length):
    return [start + i * step for i in range(length)]


def game_logic():
        start = randint(1, 50)
        step = randint(2, 10)
        progression = generate_progression(start, step, PROGRESSION_LENGTH)

        hidden_index = randint(0, PROGRESSION_LENGTH - 1)
        correct_value = progression[hidden_index]
        progression[hidden_index] = ".."

        current_value = " ".join(map(str, progression))
        return current_value, correct_value