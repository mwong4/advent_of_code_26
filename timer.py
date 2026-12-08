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
WINDOWS = os.name == "nt"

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

def windows(string):
    if WINDOWS:
        return string.replace("/", "\\")
    return string

def run_day(day, name):
    def write_code(file_path):
        with open(file_path, 'r') as file:
            file_content = file.read()
        code = """import time
_start = time.time()
{}
print(time.time() - _start)""".format(file_content)
        with open("tmp.py", 'w') as file:
            file.write(code)
    def get_time(input_path):
        os.system("py tmp.py < " + input_path + " > output.txt")
        f = float(open("output.txt").readlines()[-1])
        os.remove("output.txt")
        return f
    def delete_code():
        os.remove("tmp.py")
    print("=" * 50)
    print("-" * 50)
    print("=" * 50)
    print("Testing part 1")
    input_path = windows("\"{}/Day {:n}/_inputs/input.txt\"".format(CODE_FOLDER_PATH, day))
    for participant in PARTICIPANT_NAMES:
        if name not in participant:
            continue
        print("-" * 5)
        print(participant)
        print("-" * 5)
        file_path = "{}/Day {:n}/{}/part1.py".format(CODE_FOLDER_PATH, day, participant)
        write_code(file_path)
        outcome = [get_time(input_path) for _ in range(ROUNDS)]
        delete_code()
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
        write_code(file_path)
        outcome = [get_time(input_path) for _ in range(ROUNDS)]
        delete_code()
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
