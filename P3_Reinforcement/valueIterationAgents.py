import heapq
from collections import defaultdict


class ValueIterationAgent:
    """Batch Value Iteration agent for finite MDPs (CS188 Q1)."""

    def __init__(self, mdp, discount=0.9, iterations=100):
        self.mdp = mdp
        self.discount = discount
        self.iterations = iterations
        self.values = defaultdict(float)
        self.runValueIteration()

    def runValueIteration(self):
        for _ in range(self.iterations):
            new_values = defaultdict(float)
            for state in self.mdp.getStates():
                if self.mdp.isTerminal(state):
                    new_values[state] = 0.0
                    continue
                actions = self.mdp.getPossibleActions(state)
                if not actions:
                    new_values[state] = 0.0
                else:
                    new_values[state] = max(
                        self.computeQValueFromValues(state, a) for a in actions
                    )
            self.values = new_values

    def getValue(self, state):
        return self.values[state]

    def computeQValueFromValues(self, state, action):
        q_val = 0.0
        for next_state, prob in self.mdp.getTransitionStatesAndProbs(state, action):
            reward = self.mdp.getReward(state, action, next_state)
            q_val += prob * (reward + self.discount * self.values[next_state])
        return q_val

    def computeActionFromValues(self, state):
        if self.mdp.isTerminal(state):
            return None
        actions = self.mdp.getPossibleActions(state)
        if not actions:
            return None
        return max(actions, key=lambda a: self.computeQValueFromValues(state, a))

    def getPolicy(self, state):
        return self.computeActionFromValues(state)

    def getAction(self, state):
        return self.computeActionFromValues(state)

    def getQValue(self, state, action):
        return self.computeQValueFromValues(state, action)


class AsynchronousValueIterationAgent(ValueIterationAgent):
    """Cyclic Asynchronous Value Iteration agent (CS188 Q4)."""

    def runValueIteration(self):
        states = self.mdp.getStates()
        if not states:
            return
        for i in range(self.iterations):
            state = states[i % len(states)]
            if self.mdp.isTerminal(state):
                continue
            actions = self.mdp.getPossibleActions(state)
            if actions:
                self.values[state] = max(
                    self.computeQValueFromValues(state, a) for a in actions
                )


class PrioritizedSweepingValueIterationAgent(AsynchronousValueIterationAgent):
    """Prioritized Sweeping Value Iteration agent (CS188 Q5)."""

    def __init__(self, mdp, discount=0.9, iterations=100, theta=1e-5):
        self.theta = theta
        super().__init__(mdp, discount, iterations)

    def runValueIteration(self):
        predecessors = defaultdict(set)
        for state in self.mdp.getStates():
            if self.mdp.isTerminal(state):
                continue
            for action in self.mdp.getPossibleActions(state):
                for next_state, prob in self.mdp.getTransitionStatesAndProbs(state, action):
                    if prob > 0:
                        predecessors[next_state].add(state)

        pq = []
        best_prio = {}
        counter = 0

        def push_or_update(s, prio):
            nonlocal counter
            if s not in best_prio or prio < best_prio[s]:
                best_prio[s] = prio
                heapq.heappush(pq, (prio, counter, s))
                counter += 1

        for state in self.mdp.getStates():
            if self.mdp.isTerminal(state):
                continue
            actions = self.mdp.getPossibleActions(state)
            if not actions:
                continue
            max_q = max(self.computeQValueFromValues(state, a) for a in actions)
            diff = abs(self.values[state] - max_q)
            push_or_update(state, -diff)

        for _ in range(self.iterations):
            state = None
            while pq:
                prio, _, cand = heapq.heappop(pq)
                if best_prio.get(cand) == prio:
                    del best_prio[cand]
                    state = cand
                    break
            if state is None:
                break

            if not self.mdp.isTerminal(state):
                actions = self.mdp.getPossibleActions(state)
                if actions:
                    self.values[state] = max(
                        self.computeQValueFromValues(state, a) for a in actions
                    )

            for p in predecessors[state]:
                if self.mdp.isTerminal(p):
                    continue
                actions = self.mdp.getPossibleActions(p)
                if not actions:
                    continue
                max_q = max(self.computeQValueFromValues(p, a) for a in actions)
                diff = abs(self.values[p] - max_q)
                if diff > self.theta:
                    push_or_update(p, -diff)
