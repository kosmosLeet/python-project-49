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
    sign = choice(list(operations))
    question_user = f"{number1} {sign} {number2}"
    corr_answer = str(operations[sign](number1, number2))
    return question_user, corr_answer
