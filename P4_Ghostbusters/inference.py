import itertools
import random
from discreteDistribution import DiscreteDistribution


def manhattan(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


def observationProbability(noisyDistance, pacmanPosition, ghostPosition, jailPosition):
    """Observation model P(noisyDistance | pacmanPosition, ghostPosition)."""
    if ghostPosition == jailPosition:
        return 1.0 if noisyDistance is None else 0.0
    if noisyDistance is None:
        return 0.0
    true_dist = manhattan(pacmanPosition, ghostPosition)
    diff = abs(noisyDistance - true_dist)
    # Triangular sensor noise kernel around true Manhattan distance
    if diff == 0:
        return 0.5
    if diff == 1:
        return 0.2
    if diff == 2:
        return 0.05
    return 0.0


class ExactInference:
    """Exact HMM Bayes filter for single-ghost tracking (CS188 Q2-Q3)."""

    def __init__(self, legalPositions, jailPosition, transitionFn):
        self.legalPositions = list(legalPositions)
        self.jailPosition = jailPosition
        self.transitionFn = transitionFn
        self.beliefs = DiscreteDistribution()
        self.initializeUniformly()

    def initializeUniformly(self):
        self.beliefs = DiscreteDistribution()
        for p in self.legalPositions:
            self.beliefs[p] = 1.0
        self.beliefs.normalize()

    def observeUpdate(self, observation, pacmanPosition):
        for p in list(self.legalPositions) + [self.jailPosition]:
            prob = observationProbability(observation, pacmanPosition, p, self.jailPosition)
            self.beliefs[p] = self.beliefs[p] * prob
        self.beliefs.normalize()

    def elapseTime(self):
        new_beliefs = DiscreteDistribution()
        for old_pos, old_prob in self.beliefs.items():
            if old_prob == 0.0:
                continue
            for new_pos, trans_prob in self.transitionFn(old_pos).items():
                new_beliefs[new_pos] += old_prob * trans_prob
        new_beliefs.normalize()
        self.beliefs = new_beliefs

    def getBeliefDistribution(self):
        return self.beliefs


class ParticleFilter:
    """Sequential Importance Resampling particle filter for single ghost (CS188 Q5-Q7)."""

    def __init__(self, legalPositions, jailPosition, transitionFn, numParticles=300, seed=0):
        self.legalPositions = list(legalPositions)
        self.jailPosition = jailPosition
        self.transitionFn = transitionFn
        self.numParticles = numParticles
        self._rng = random.Random(seed)
        self.particles = []
        self.initializeUniformly()

    def initializeUniformly(self):
        n = len(self.legalPositions)
        self.particles = [self.legalPositions[i % n] for i in range(self.numParticles)]

    def observeUpdate(self, observation, pacmanPosition):
        weights = DiscreteDistribution()
        for p in self.particles:
            weights[p] += observationProbability(observation, pacmanPosition, p, self.jailPosition)
        if weights.total() == 0.0:
            self.initializeUniformly()
        else:
            weights.normalize()
            self.particles = [weights.sample(self._rng) for _ in range(self.numParticles)]

    def elapseTime(self):
        new_particles = []
        for p in self.particles:
            dist = self.transitionFn(p)
            new_particles.append(dist.sample(self._rng))
        self.particles = new_particles

    def getBeliefDistribution(self):
        dist = DiscreteDistribution()
        for p in self.particles:
            dist[p] += 1.0
        dist.normalize()
        return dist


class JointParticleFilter:
    """Joint particle filter for tracking multiple ghosts simultaneously (CS188 Q8-Q10)."""

    def __init__(self, legalPositions, jailPositions, transitionFn, numGhosts=2, numParticles=600, seed=0):
        self.legalPositions = list(legalPositions)
        self.jailPositions = list(jailPositions)
        self.transitionFn = transitionFn
        self.numGhosts = numGhosts
        self.numParticles = numParticles
        self._rng = random.Random(seed)
        self.particles = []
        self.initializeUniformly()

    def initializeUniformly(self):
        combos = list(itertools.product(self.legalPositions, repeat=self.numGhosts))
        self._rng.shuffle(combos)
        self.particles = [combos[i % len(combos)] for i in range(self.numParticles)]

    def observeUpdate(self, observations, pacmanPosition):
        weights = DiscreteDistribution()
        for particle in self.particles:
            w = 1.0
            for i in range(self.numGhosts):
                w *= observationProbability(observations[i], pacmanPosition, particle[i], self.jailPositions[i])
            if w > 0.0:
                weights[particle] += w
        if weights.total() == 0.0:
            self.initializeUniformly()
        else:
            weights.normalize()
            self.particles = [weights.sample(self._rng) for _ in range(self.numParticles)]

    def elapseTime(self):
        new_particles = []
        for particle in self.particles:
            new_p = tuple(self.transitionFn(pos).sample(self._rng) for pos in particle)
            new_particles.append(new_p)
        self.particles = new_particles

    def getBeliefDistribution(self):
        dist = DiscreteDistribution()
        for p in self.particles:
            dist[p] += 1.0
        dist.normalize()
        return dist
