import secrets

DESCRIPTION = 'Answer "yes" if given number is prime. Otherwise answer "no".'
MIN_NUMBER = 1
MAX_NUMBER = 100


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, number):
        if number % divisor == 0:
            return False
    return True


def generate_round():
    numbers = secrets.choice(range(MIN_NUMBER, MAX_NUMBER + 1))
    if is_prime(numbers):
        correct_answer = 'yes'
    else:
        correct_answer = 'no'
    return str(numbers), correct_answer