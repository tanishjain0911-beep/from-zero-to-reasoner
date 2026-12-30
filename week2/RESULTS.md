# Week 2 results

Base model: Qwen2.5-0.5B-Instruct, before any training. Scores are from `scorecard.py` with `--k 4`, temperature 1 and at most 300 new tokens, on a Kaggle T4.

| Task | Level | Questions | Base accuracy | Mixed groups | Average length (tokens) | Cut off |
|---|---|---|---|---|---|---|
| **Water (my pick)** | 1: litres only | 100 | **22.8%** | **61%** | 130 | 5.5% |
| Water | 2: cubic metres to litres | 100 | 18.0% | 52% | 174 | 11.0% |
| Water | 3: a leak | 100 | 10.8% | 39% | 234 | 44.5% |
| Water | 4: water already inside | 100 | 4.8% | 17% | 196 | 24.0% |
| Calendar | 1 | 50 | 0.5% | 2% | 141 | 8.0% |
| Calendar | 2 * | 50 | 0.0% | 0% | 187 | 31.5% |
| Countdown | 1 | 50 | 1.0% | 4% | 104 | 9.5% |
| Countdown | 2 * | 50 | 0.0% | 0% | 24 | 0.5% |

\* Run with an earlier wording of the question, without the final reminder to think briefly and use the `<answer>` tags. I did not run these again, because level 1 was already too hard.

## My pick: water

I picked the water task because the base model can already solve some of it: 22.8% at level 1, and 61% of the groups are mixed. I read ten answers per task. In the water answers, Qwen almost always knew that it had to divide, but it made mistakes in the division, forgot the `<answer>` tags, or did not stop in time. For example, for a tank of 8300 litres and a pump of 83 litres per minute, it found the right answer, 100, and then added an extra step and finished with 300. At level 3 a new mistake appeared: it often added the leak instead of subtracting it. I did not pick calendar or Countdown because they were too hard for this model, not only a format problem. All ten calendar dates I read were wrong, even when I ignored the missing tags, and in Countdown it rarely tried different combinations or checked its result. In both tasks almost every group gets only zeros.
