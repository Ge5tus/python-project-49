import secrets

DESCRIPTION = 'Find the greatest common divisor of given numbers.'
MIN_NUMBER = 1
MAX_NUMBER = 100


def gcd(a, b):
    while b != 0:
        remainder = a % b
        a = b
        b = remainder
    return a


def generate_round():
    first_number = secrets.choice(range(MIN_NUMBER, MAX_NUMBER + 1))
    second_number = secrets.choice(range(MIN_NUMBER, MAX_NUMBER + 1))
    question = f"{first_number} {second_number}"
    correct_answer = str(gcd(first_number, second_number))
    return question, correct_answer





