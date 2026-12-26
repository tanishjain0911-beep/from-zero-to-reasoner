"""Plot vanilla vs baseline REINFORCE, three seeds each, from the saved .npy lengths."""
import matplotlib.pyplot as plt
import numpy as np

WINDOW = 20
colours = {"vanilla": "tab:orange", "baseline": "tab:blue"}
styles = ["-", "--", ":"]  # one line style per seed

plt.figure(figsize=(9, 5))
for name, colour in colours.items():
    for seed in range(3):
        lengths = np.load(f"{name}_seed{seed}.npy")
        smooth = np.convolve(lengths, np.ones(WINDOW) / WINDOW, mode="valid")
        plt.plot(range(WINDOW, len(lengths) + 1), smooth, color=colour,
                 linestyle=styles[seed], label=f"{name}, seed {seed}")

plt.xlabel("episode")
plt.ylabel(f"steps balanced ({WINDOW}-episode mean, max 500)")
plt.ylim(0, 510)
plt.title("REINFORCE on CartPole-v1: vanilla (normalised returns) vs learned baseline V(s)")
plt.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.13))
plt.grid(alpha=0.3)
plt.savefig("baseline_vs_vanilla.png", dpi=150, bbox_inches="tight")
print("saved baseline_vs_vanilla.png")
