"""Calendar task: what date is N days after a given date? Harder levels use bigger gaps."""
import random
import re
from datetime import date, datetime, timedelta

GAPS = {1: (5, 40), 2: (41, 120), 3: (121, 500)}  # level: (smallest, largest) number of days
FORMATS = ["%d %B %Y", "%B %d %Y", "%d %b %Y", "%b %d %Y", "%Y-%m-%d"]
END = ("Think step by step, but keep it short. Then finish with the final answer in tags, "
       "like this: <answer>your answer</answer>")


def write_date(d):
    return f"{d.day} {d:%B %Y}"  # for example: 26 April 2027


def generate(level, n, seed=0):
    rng = random.Random(f"calendar-{level}-{seed}")
    problems = []
    for _ in range(n):
        start = date(2024, 1, 1) + timedelta(days=rng.randint(0, 1460))
        gap = rng.randint(*GAPS[level])
        end = start + timedelta(days=gap)
        question = (f"What date is {gap} days after {write_date(start)}? "
                    "Write the date as day, month name, year. " + END)
        problems.append({"question": question, "answer": write_date(end)})
    return problems


def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def read_date(text):
    """Turn '26 April 2027', 'April 26th, 2027' or '2027-04-26' into a date, or None."""
    text = re.sub(r"(\d)(st|nd|rd|th)\b", r"\1", text)
    text = text.replace(",", " ").strip(" .")
    text = " ".join(text.split())
    for fmt in FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    return None


def reward(problem, completion):
    answer = extract_answer(completion)
    if answer is None:
        return 0.0
    given = read_date(answer)
    if given is None:
        return 0.0
    return 1.0 if given == read_date(problem["answer"]) else 0.0
