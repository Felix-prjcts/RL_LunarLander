# RL project - Lunar Lander

M2 project on reinforcement learning. We use the `LunarLander-v3` environment from Gymnasium (discrete actions, gravity -10, no wind).
The goal is to land between the two flags. An episode is considered solved above 200 points.

We tried tabular methods on a discretised state space (Q-learning, SARSA, Monte Carlo) and then a DQN.

### Random policy

Actions are chosen at random. The lander crashes very quickly.

![random](videos/random_demo.gif)

### Heuristic

The heuristic given by Gymnasium (`heuristic` in `lunar_lander.py`). We used it as a reference and to collect states for the discretisation.

![heuristic](videos/heuristic_demo.gif)

### Monte Carlo

![monte carlo](videos/Monte%20Carlo_demo.gif)

### Q-learning

![q-learning](videos/Q-learning_demo.gif)

### SARSA

![sarsa](videos/SARSA_demo.gif)

### DQN

DQN trained with the MSE loss (seed 2, our best model). The episode is on a test seed never seen during training.

![dqn](videos/dqn_demo.gif)

## Results

Mean return over 1000 evaluation episodes (greedy policy):

| Policy | Mean return |
|---|---|
| Random | -181 |
| Monte Carlo | 8 |
| Q-learning | 88 |
| SARSA | 91 |
| Heuristic | 234 |
| DQN (MSE, 3 seeds) | 250 |

The tabular methods are mean over 3 seeds trained for 50 000 episodes. DQN only needs 1000 episodes to go above 200.

The videos can be generated again with the last cells of the notebooks.
