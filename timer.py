import time
import os
import sys
from io import StringIO
from contextlib import redirect_stdout
from statistics import variance

CODE_FOLDER_PATH = "./Code"
PARTICIPANT_NAMES = ["Connor", "Steven", "Max"]
DAYS = 12
ROUNDS = 10

def get_input(day, participant):
    if len(sys.argv) < 2:
        print("Bad input, please include a day number.")
        return
    if len(sys.argv) > 3:
        print("Bad input, please include only one day number.")
        return
    temp = int(sys.argv[1])
    if temp <= 0:
        print("Bad input, day must be positive.")
        return
    if temp > DAYS:
        print("Bad input, day must be less than " + str(DAYS))
    day.append(temp)
    if len(sys.argv) == 3:
        participant[0] = sys.argv[2]


def run_day(day, name):
    def get_time(file_path):
        with open(file_path, 'r') as file:
            file_content = file.read()
        code = """import time
start = time.time()
{}
print(time.time() - start)""".format(file_content).replace("__file__", "'" + file_path + "'")
        f = StringIO()
        with redirect_stdout(f):
            exec(code)
        return float(f.getvalue().splitlines()[-1])
    print("=" * 50)
    print("-" * 50)
    print("=" * 50)
    print("Testing part 1")
    for participant in PARTICIPANT_NAMES:
        if name not in participant:
            continue
        print("-" * 5)
        print(participant)
        print("-" * 5)
        file_path = "{}/Day {:n}/{}/part1.py".format(CODE_FOLDER_PATH, day, participant)
        outcome = [get_time(file_path) for _ in range(ROUNDS)]
        print(outcome)
        print(sum(outcome) / ROUNDS)
        print(variance(outcome))
    print("-" * 50)
    print("-" * 50)
    print("Testing part 2")
    for participant in PARTICIPANT_NAMES:
        if name not in participant:
            continue
        print("-" * 5)
        print(participant)
        print("-" * 5)
        file_path = "{}/Day {:n}/{}/part2.py".format(CODE_FOLDER_PATH, day, participant)
        outcome = [get_time(file_path) for _ in range(ROUNDS)]
        print(outcome)
        print(sum(outcome) / ROUNDS)
        print(variance(outcome))
    print("=" * 50)
    print("-" * 50)
    print("=" * 50)
        


if __name__ == "__main__":
    day = []
    participant = [""]
    get_input(day, participant)
    if day == []:
        sys.exit(1)
    run_day(day[0], participant[0])
