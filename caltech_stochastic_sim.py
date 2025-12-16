import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_context('notebook')
sns.set_theme(style="darkgrid")

n_flips : int = 1000
p : float = 0.5
n_sims : int = 1000

def heads_tails(outcomes) -> list[str]:
    coin_outcomes : list[str] = []
    for flip in outcomes:
        if flip > p:
            coin_outcomes.append("Heads")
        elif flip < p:
            coin_outcomes.append("Tails")
    return coin_outcomes


def test_sim(outcomes, p_value : float) -> str:
    heads_or_tails : list[bool] = [outcome < p_value for outcome in outcomes]
    n_heads : int = np.sum(heads_or_tails)
    p_heads : float = n_heads / n_flips
    return f"Expected p = {p}, Simulated p = {p_heads}"


def random_walk(outcomes, p_value : float):
    n_steps = len(outcomes)
    position = np.zeros(n_steps)

    for i, outcome in enumerate(outcomes):
        if outcome < p_value:
            step = -1
        else:
            step = 1

        position[i] = position[i-1] + step

    return position


def plot_process(positions):
    n_steps = len(positions)
    time_steps = np.arange(0, n_steps, 1)
    return plt.plot(time_steps, positions)


def show_process():
    plt.xlabel("Time")
    plt.ylabel("Position")
    plt.show()


def snapshot_hist(positions, t_slice : int):
    plt.hist(positions[:, t_slice - 1], bins=20, density=True, normed=True)
    plt.xlabel("Position")
    plt.ylabel("Probability")
    plt.show()

for i in range(n_sims):
    flips = np.random.rand(n_flips)
    displacements = random_walk(flips, p)
    plot_process(displacements)





