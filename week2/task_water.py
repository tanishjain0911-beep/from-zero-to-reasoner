"""Water task: how many minutes until a tank is full?

Level 1: everything in litres, one division.
Level 2: the tank is in cubic metres, so convert to litres first.
Level 3: the tank also leaks, so subtract the leak from the pump.
Level 4: some water is already inside, so subtract it from the room.
"""
import random
import re

END = ("Think step by step, but keep it short. Then finish with the final answer in tags, "
       "like this: <answer>your answer</answer>")


def generate(level, n, seed=0):
    if level not in (1, 2, 3, 4):
        raise ValueError("the water task has levels 1 to 4")
    rng = random.Random(f"water-{level}-{seed}")
    problems = []
    for _ in range(n):
        net = rng.randint(10, 100)  # litres gained per minute
        minutes = rng.randint(2, 30) * 10  # the answer
        leak = inside = 0
        if level == 3:
            net, leak = rng.randint(1, 9) * 10, rng.randint(1, 5) * 10
        if level == 4:
            inside = rng.randint(1, 20) * 100  # litres already in the tank
        room = net * minutes + inside  # litres
        size = f"{room} litres" if level == 1 else f"{room / 1000:g} cubic metres"
        if inside:
            tank = f"A tank has room for {size} of water. It already contains {inside} litres."
        else:
            tank = f"An empty tank has room for {size} of water."
        flow = f"A pump adds {net + leak} litres per minute."
        if leak:
            flow += f" At the same time, {leak} litres per minute leak out."
        fact = "" if level == 1 else "(1 cubic metre = 1000 litres.) "
        question = (f"{tank} {flow} How many minutes does it take until the tank is full? "
                    f"{fact}Answer with one number. {END}")
        problems.append({"question": question, "answer": minutes})
    return problems


def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def reward(problem, completion):
    answer = extract_answer(completion)
    if answer is None:
        return 0.0
    numbers = re.findall(r"-?\d+(?:\.\d+)?", answer.replace(",", ""))
    if len(numbers) != 1:  # no number, or several guesses
        return 0.0
    return 1.0 if float(numbers[0]) == problem["answer"] else 0.0
