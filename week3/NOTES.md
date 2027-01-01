# Week 3: GRPO from scratch

## How one training step works

In each normal training step, the model gets 32 new questions and answers each one 8 times. Each question has only one correct answer. If the model's answer is correct, it gets a reward of 1, or else 0. Only the mixed groups teach the model something, that is, the groups where not all 8 answers are right and not all 8 are wrong. Some should be right and some should be wrong, so that the model can understand what is correct and what is wrong. That is exactly what "group relative" means.

Each answer's reward is compared with the group's average. If it's above the average, the log probability of that answer is pushed up, and if it's below the average, it's pushed down. Each batch gets two updates before the model moves on to a new batch of 32 questions.

## The loss, line by line

First, we calculate the nudge for each token. We find the ratio, which is the probability of the token now divided by its probability when the answer was written. We multiply it by the advantage, which is the reward of that answer minus the group's average, divided by the standard deviation of the group. While calculating this, the ratio is also clipped between 0.8 and 1.2, so that the probability of a token is not changed drastically.

Then we find the KL, which measures how much the log probabilities have moved from the starting model. If nothing has changed, it's zero. This is to keep the model from going too far away and giving gibberish results.

From the nudge, we subtract the KL multiplied by beta, which decides how much penalty to give. Short answers are filled up with padding, so we multiply by the mask, which turns the padding into zero. This gives the token score.

Then we calculate the answer score by adding all the token scores and dividing by the number of real tokens, where the mask is 1.

PyTorch always makes the loss smaller, but we want the score bigger. So we take the average of all the answer scores, flip the sign and return that as the loss.

old_logp and ref_logp are under no_grad because they are just fixed numbers which we compare with, but logp is not, because it comes from the model we are training, so the learning has to go through it.

## Experiments

After the normal training, I ran the experiments. With the normal settings (G = 8 and beta = 0.02), the accuracy reached 80.4% after 300 steps, and 36 answers which were right before became wrong after training.

When I used G = 2 instead of G = 8, the accuracy reached 86.9%, much more than the 80.4% earlier, and the number of answers that went from right to wrong also reduced to 20. This surprised me and was against my expectation. The probable reason I have for this is that addition is an easier task, so practising on a greater number of questions helps more. For G = 2, there were 128 questions in each step, against just 32 for G = 8. So practising on more questions made the model learn better than repeating the same questions again and again.

Next, beta. In normal training, beta was 0.02. When beta was 1, the accuracy was just 53.4%, because the leash was too short and the model couldn't move its log probabilities far from the weak reference model. But for beta = 0, when there was no leash, the accuracy was 77.5%, almost equal to normal training.
