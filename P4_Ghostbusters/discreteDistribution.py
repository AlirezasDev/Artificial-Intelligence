import random


class DiscreteDistribution(dict):
    """Discrete probability distribution over states (CS188 Project 4)."""

    def __getitem__(self, key):
        return dict.get(self, key, 0.0)

    def copy(self):
        return DiscreteDistribution(dict.copy(self))

    def argMax(self):
        if not self:
            return None
        return max(self.items(), key=lambda kv: kv[1])[0]

    def total(self):
        return float(sum(self.values()))

    def normalize(self):
        t = self.total()
        if t == 0.0:
            return
        for k in list(self.keys()):
            self[k] = self[k] / t

    def sample(self, rng=None):
        r_gen = rng if rng is not None else random
        total = self.total()
        if total == 0.0:
            return None
        pick = r_gen.random() * total
        acc = 0.0
        last_key = None
        for k, v in self.items():
            last_key = k
            acc += v
            if pick <= acc:
                return k
        return last_key
