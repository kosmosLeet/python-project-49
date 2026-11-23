from random import randint, choice


RULE = 'What is the result of the expression?'


def game_logic():
    operations = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
    }
    number1 = randint(1, 100)
    number2 = randint(1, 100)
    operator = choice(list(operations))
    question_user = f'{number1} {operator} {number2}'
    corr_answer = operations[operator](number1, number2)
    return question_user, corr_answer