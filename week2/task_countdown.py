"""Countdown task: combine the given numbers, each used once, to reach a target.

Level 1: 3 numbers up to 10. Level 2: 4 numbers up to 20. Level 3: 5 numbers up to 30.
"""
import ast
import operator
import random
import re
from fractions import Fraction

OPS = {ast.Add: operator.add, ast.Sub: operator.sub,
       ast.Mult: operator.mul, ast.Div: operator.truediv}
END = ("Think step by step, but keep it short. Then finish with the final answer in tags, "
       "like this: <answer>your answer</answer>")


def generate(level, n, seed=0):
    rng = random.Random(f"countdown-{level}-{seed}")
    problems = []
    while len(problems) < n:
        numbers = [rng.randint(1, 10 * level) for _ in range(level + 2)]
        solution, target = str(numbers[0]), numbers[0]
        for x in numbers[1:]:
            op = rng.choice("+-*")
            solution = f"({solution} {op} {x})"
            target = {"+": target + x, "-": target - x, "*": target * x}[op]
        if not 10 <= target <= 100:
            continue  # too small or too big: try again
        shown = rng.sample(numbers, len(numbers))  # shuffled, so the order gives nothing away
        question = (f"Use the numbers {', '.join(map(str, shown))} to make {target}. "
                    "Use each number exactly once. You may use +, -, *, / and brackets. "
                    "The final answer must be the calculation. " + END)
        problems.append({"question": question, "answer": solution,
                         "numbers": numbers, "target": target})
    return problems


def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def calculate(node, used):
    """Work out a parsed calculation, and note every number it uses in the list `used`."""
    if isinstance(node, ast.Constant) and type(node.value) is int:
        used.append(node.value)
        return Fraction(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        left, right = calculate(node.left, used), calculate(node.right, used)
        return OPS[type(node.op)](left, right)
    raise ValueError("only whole numbers and + - * / are allowed")


def reward(problem, completion):
    answer = extract_answer(completion)
    if answer is None:
        return 0.0
    text = answer.replace("×", "*").replace("÷", "/")
    sides = [side.strip() for side in text.split("=")]  # "7 * 2 + 3 = 17" -> two sides
    text = sides[1] if len(sides) > 1 and sides[0].isdigit() else sides[0]  # skip a leading "17 ="
    used = []
    try:
        value = calculate(ast.parse(text, mode="eval").body, used)
    except (SyntaxError, ValueError, ZeroDivisionError, RecursionError, MemoryError):
        return 0.0
    right_numbers = sorted(used) == sorted(problem["numbers"])
    return 1.0 if right_numbers and value == problem["target"] else 0.0
