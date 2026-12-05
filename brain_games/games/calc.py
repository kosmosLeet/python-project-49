import operator
from random import choice, randint

RULE = "What is the result of the expression?"


def game_logic():
    operations = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
    }

    number1 = randint(1, 100)
    number2 = randint(1, 100)
    operation = choice(list(operations))
    question_user = f"{number1} {operation} {number2}"
    corr_answer = str(operations[operation](number1, number2))
    return question_user, corr_answer
