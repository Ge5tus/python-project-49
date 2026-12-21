# модуль игры (игра "Калькулятор")
import secrets

DESCRIPTION = 'What is the result of the expression?'
MIN_NUMBER = 1
MAX_NUMBER = 100
OPERATORS = ['+', '-', '*']


def calculate(first, operator, second):
    match operator:
        case '+':
            return first + second
        case '-':
            return first - second
        case '*':
            return first * second
        case _:
            raise ValueError(f"Unknown operator: {operator}")


def generate_round():
    first_number = secrets.choice(range(MIN_NUMBER, MAX_NUMBER + 1))
    second_number = secrets.choice(range(MIN_NUMBER, MAX_NUMBER + 1))
    operator = secrets.choice(OPERATORS)
    question = f"{first_number} {operator} {second_number}"
    correct_answer = str(calculate(first_number, operator, second_number))
    return question, correct_answer
