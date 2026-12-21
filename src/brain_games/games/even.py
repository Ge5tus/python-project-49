import secrets

import prompt

ROUNDS_COUNT = 3
MIN_NUMBER = 1
MAX_NUMBER = 100


def is_even(number):
    return number % 2 == 0


def play_even():
    print("Welcome to the Brain Games!")
    name = prompt.string("May I have your name? ")
    print(f"Hello, {name}!")
    print('Answer "yes" if the number is even, otherwise answer "no".')

    for _ in range(ROUNDS_COUNT):
        number = secrets.choice(range(MIN_NUMBER, MAX_NUMBER + 1))
        if is_even(number):
            correct_answer = "yes"
        else:
            correct_answer = "no"

        print(f"Question: {number}")
        answer = prompt.string("Your answer: ")

        if answer != correct_answer:
            print(
                f"'{answer}' is the wrong answer ;(. "
                f"The correct answer was '{correct_answer}'."
            )
            print(f"Let's try again, {name}!")
            return

        print("Correct!")

    print(f"Congratulations, {name}!")