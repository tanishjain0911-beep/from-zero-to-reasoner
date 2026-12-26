# Week 1: did the baseline help?

I trained REINFORCE on CartPole for 500 episodes with seeds 0, 1 and 2, with and without a learned baseline V(s) (default settings). "Vanilla" is the starter's version, which normalises returns within each episode, so this compares a crude baseline with a learned one.

![Six curves](baseline_vs_vanilla.png)

| Seed | Vanilla: mean length | Baseline: mean length | Vanilla: first reaches 200* | Baseline: first reaches 200* |
|---|---|---|---|---|
| 0 | 112.9 | 128.4 | episode 322 | episode 122 |
| 1 | 143.1 | 361.1 | episode 104 | episode 97 |
| 2 | 160.1 | 392.9 | episode 276 | episode 67 |
| Average | 138.7 | 294.2 | | |

*20-episode mean.

**Speed: yes.** For every seed, the baseline reached a mean length of 200 sooner (only slightly for seed 1), and its average length over training was about twice as high.

**Seed disagreement: no.** The baseline runs were further apart (128 to 393) than the vanilla runs (113 to 160). Baseline seed 0 collapsed around episode 150, from about 220 steps to about 23, and took roughly 200 episodes to recover. Vanilla runs also had large drops.

**Why it should help.** The policy gradient is E[∇log π(a|s) · G]. The return G is noisy, so I subtract V(s), the return expected from that state. An action is then pushed up only if it did better than expected.

This does not change the average gradient. V(s) is the same for every action, and the action probabilities always add up to 1, so its part cancels:

Σ_a π(a|s) ∇log π(a|s) V(s) = V(s) ∇ Σ_a π(a|s) = V(s) ∇1 = 0

This works only because V depends on the state and not on the action. A baseline B(s, a) would not cancel in general, and would bias the gradient.

**Why the seeds can still disagree.** The baseline lowers the noise in each gradient estimate, but it does not guarantee stable training. The policy collects its own data, so one bad update can lead to short episodes and poor data afterwards. That may be what happened with seed 0, but I did not test it.

**Limits.** Three seeds are too few for a firm conclusion, and I did not measure the gradient variance directly. My vanilla seed 0 run also ended much lower than the example in the README (which reached 500), so results vary between setups even with the same seed.
