import secrets

DESCRIPTION = "What number is missing in the progression?"
PROGRESSION_LENGTH = 10
MIN_START = 1
MAX_START = 100
MIN_STEP = 1
MAX_STEP = 10


def make_progression(start, step, length):
    progression = []
    for index in range(length):
        progression.append(start + index * step)
    return progression


def generate_round():
    start = secrets.choice(range(MIN_START, MAX_START + 1))
    step = secrets.choice(range(MIN_STEP, MAX_STEP + 1))
    progression = make_progression(start, step, PROGRESSION_LENGTH)
    hidden_index = secrets.choice(range(PROGRESSION_LENGTH))
    correct_answer = str(progression[hidden_index])
    progression[hidden_index] = ".."
    question = " ".join(map(str, progression))
    return question, correct_answer