import random
from mdp import GridworldMDP
from valueIterationAgents import (
    ValueIterationAgent,
    AsynchronousValueIterationAgent,
    PrioritizedSweepingValueIterationAgent,
)
from qlearningAgents import QLearningAgent, ApproximateQAgent
import analysis


BOOK_GRID = [
    [" ", " ", " ", +1],
    [" ", "#", " ", -1],
    ["S", " ", " ", " "],
]


def test_value_iteration_variants():
    mdp = GridworldMDP(BOOK_GRID, livingReward=0.0, noise=0.2)
    vi = ValueIterationAgent(mdp, discount=0.9, iterations=100)
    avi = AsynchronousValueIterationAgent(mdp, discount=0.9, iterations=1000)
    psvi = PrioritizedSweepingValueIterationAgent(mdp, discount=0.9, iterations=200)

    # Optimal policy from start (0, 2) goes north around the wall toward +1
    assert vi.getPolicy((0, 2)) == "north"
    assert vi.getPolicy((2, 0)) == "east"
    assert abs(vi.getValue((2, 0)) - avi.getValue((2, 0))) < 1e-2
    assert abs(vi.getValue((2, 0)) - psvi.getValue((2, 0))) < 1e-2


def test_q_learning_converges_on_gridworld():
    mdp = GridworldMDP(BOOK_GRID, livingReward=0.0, noise=0.0)
    agent = QLearningAgent(mdp.getPossibleActions, alpha=0.5, epsilon=0.2, gamma=0.9, seed=7)
    rng = random.Random(7)

    for _ in range(400):
        state = (0, 2)
        for _ in range(50):
            if mdp.isTerminal(state):
                break
            action = agent.getAction(state)
            transitions = mdp.getTransitionStatesAndProbs(state, action)
            r = rng.random()
            acc = 0.0
            next_state = transitions[-1][0]
            for s_next, p in transitions:
                acc += p
                if r <= acc:
                    next_state = s_next
                    break
            reward = mdp.getReward(state, action, next_state)
            agent.update(state, action, next_state, reward)
            state = next_state

    assert agent.getPolicy((2, 0)) == "east"
    assert agent.getValue((2, 0)) > 0.85


def test_approximate_q_agent_updates_weights():
    def feats(s, a):
        return {"bias": 1.0, "dist": -float(abs(s[0] - 3) + abs(s[1] - 0))}

    agent = ApproximateQAgent(lambda s: ("north", "east"), feats, alpha=0.1, epsilon=0.0, gamma=0.9)
    agent.update((2, 0), "east", (3, 0), 1.0)
    assert agent.getWeights()["bias"] > 0.0


def test_analysis_parameters():
    assert analysis.question2() == (0.9, 0.0)
    assert analysis.question8() == "NOT POSSIBLE"
