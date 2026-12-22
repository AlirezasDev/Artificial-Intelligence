import random
from collections import defaultdict


class QLearningAgent:
    """Tabular Q-Learning agent with epsilon-greedy exploration (CS188 Q6-Q8)."""

    def __init__(self, actionFn, alpha=0.5, epsilon=0.1, gamma=0.9, seed=0):
        self.actionFn = actionFn
        self.alpha = float(alpha)
        self.epsilon = float(epsilon)
        self.discount = float(gamma)
        self.q_values = defaultdict(float)
        self._rng = random.Random(seed)

    def getLegalActions(self, state):
        return self.actionFn(state)

    def getQValue(self, state, action):
        return self.q_values[(state, action)]

    def computeValueFromQValues(self, state):
        actions = self.getLegalActions(state)
        if not actions:
            return 0.0
        return max(self.getQValue(state, a) for a in actions)

    def computeActionFromQValues(self, state):
        actions = self.getLegalActions(state)
        if not actions:
            return None
        best_val = self.computeValueFromQValues(state)
        best_actions = [a for a in actions if self.getQValue(state, a) == best_val]
        return self._rng.choice(best_actions)

    def getAction(self, state):
        actions = self.getLegalActions(state)
        if not actions:
            return None
        if self._rng.random() < self.epsilon:
            return self._rng.choice(actions)
        return self.computeActionFromQValues(state)

    def update(self, state, action, nextState, reward):
        sample = reward + self.discount * self.computeValueFromQValues(nextState)
        old = self.q_values[(state, action)]
        self.q_values[(state, action)] = (1.0 - self.alpha) * old + self.alpha * sample

    def getPolicy(self, state):
        return self.computeActionFromQValues(state)

    def getValue(self, state):
        return self.computeValueFromQValues(state)


class ApproximateQAgent(QLearningAgent):
    """Linear function-approximation Q-Learning agent (CS188 Q10)."""

    def __init__(self, actionFn, featureExtractor, alpha=0.2, epsilon=0.05, gamma=0.8, seed=0):
        super().__init__(actionFn, alpha=alpha, epsilon=epsilon, gamma=gamma, seed=seed)
        self.featureExtractor = featureExtractor
        self.weights = defaultdict(float)

    def getWeights(self):
        return self.weights

    def getQValue(self, state, action):
        features = self.featureExtractor(state, action)
        return sum(self.weights[f] * val for f, val in features.items())

    def update(self, state, action, nextState, reward):
        diff = (reward + self.discount * self.computeValueFromQValues(nextState)) - self.getQValue(state, action)
        features = self.featureExtractor(state, action)
        for f, val in features.items():
            self.weights[f] += self.alpha * diff * val
