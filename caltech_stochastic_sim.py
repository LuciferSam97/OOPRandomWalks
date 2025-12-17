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


def random_walk(p_value : float, n_events : int, n_simulations : int):

    sim_positions = np.zeros((n_simulations, n_events))

    for i in range(n_simulations):
        for j in range(1, n_events):
            flip = np.random.rand()
            if flip < p_value:
                step = -1
            else:
                step = 1
            sim_positions[i, j] = sim_positions[i, j-1] + step

    return sim_positions


def plot_process(positions : np.ndarray):
    n_steps = len(positions[0,:])
    n_simulations = len(positions[:,0])
    time_steps = np.arange(0, n_steps, 1)

    for i in range(n_simulations):
        plt.plot(time_steps, positions[i,:])


def show_process():
    plt.xlabel("Time")
    plt.ylabel("Position")
    plt.show()


def snapshot_hist(positions : np.ndarray, t_slice : int):
    plt.hist(positions[:, t_slice - 1], bins=20, density=True)
    plt.xlabel("Position")
    plt.ylabel("Probability")
    plt.xlim([-100, 100])
    plt.show()


def mean_pos(positions : np.ndarray):
    n_steps = len(positions[0, :])
    mean_position = np.zeros(n_steps)
    time_steps = np.arange(0, n_steps, 1)

    for i in range(n_steps):
        mean_position[i] = np.mean(positions[:, i])

    plt.plot(time_steps, mean_position, 'r-')


def mean_squared_disp(positions : np.ndarray):
    n_steps = len(positions[0, :])
    mds = np.zeros(n_steps)
    time_steps = np.arange(0, n_steps, 1)

    for i in range(n_steps):
        mds[i] = np.mean(positions[:, i]**2)

    plt.plot(time_steps, mds)
    plt.xlabel("Time")
    plt.ylabel("Mean Square Displacement")
    plt.ylim([0, 1100])
    plt.show()

displacements = random_walk(0.5, 1000, 1000)
plot_process(displacements)
mean_pos(displacements)
show_process()
mean_squared_disp(displacements)