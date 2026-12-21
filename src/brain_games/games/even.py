# модуль игры (игра "Проверка на четность")
import secrets

DESCRIPTION = 'Answer "yes" if the number is even, otherwise answer "no".'
MIN_NUMBER = 1
MAX_NUMBER = 100


def is_even(number):
    return number % 2 == 0


def generate_round():
    number = secrets.choice(range(MIN_NUMBER, MAX_NUMBER + 1))
    if is_even(number):
        correct_answer = 'yes'
    else:
        correct_answer = 'no'
    return str(number), correct_answer

