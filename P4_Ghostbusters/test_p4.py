from discreteDistribution import DiscreteDistribution
from inference import ExactInference, ParticleFilter, JointParticleFilter, manhattan
from bustersAgents import GreedyBustersAgent


LEGAL = [(x, y) for x in range(4) for y in range(4)]
JAIL = (-1, -1)


def uniform_neighbor_transition(pos):
    if pos == JAIL:
        return DiscreteDistribution({JAIL: 1.0})
    x, y = pos
    nbrs = [(x, y)]
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        if (x + dx, y + dy) in LEGAL:
            nbrs.append((x + dx, y + dy))
    dist = DiscreteDistribution({p: 1.0 / len(nbrs) for p in nbrs})
    return dist


def test_exact_inference_locates_ghost():
    inf = ExactInference(LEGAL, JAIL, uniform_neighbor_transition)
    true_ghost = (3, 2)
    for pac in [(0, 0), (3, 0), (0, 3), (3, 3)]:
        inf.observeUpdate(manhattan(pac, true_ghost), pac)
    assert inf.getBeliefDistribution().argMax() == true_ghost
    inf.elapseTime()
    assert abs(inf.getBeliefDistribution().total() - 1.0) < 1e-9


def test_particle_filter_tracks_ghost():
    pf = ParticleFilter(LEGAL, JAIL, uniform_neighbor_transition, numParticles=500, seed=42)
    true_ghost = (2, 3)
    for pac in [(0, 0), (3, 0), (0, 3), (2, 3)]:
        pf.observeUpdate(manhattan(pac, true_ghost), pac)
    assert pf.getBeliefDistribution().argMax() == true_ghost


def test_joint_particle_filter_tracks_two_ghosts():
    jpf = JointParticleFilter(
        LEGAL, [JAIL, (-2, -2)], uniform_neighbor_transition, numGhosts=2, numParticles=1000, seed=42
    )
    g1, g2 = (0, 3), (3, 0)
    for pac in [(0, 0), (3, 3), (0, 3), (3, 0)]:
        jpf.observeUpdate([manhattan(pac, g1), manhattan(pac, g2)], pac)
    assert jpf.getBeliefDistribution().argMax() == (g1, g2)


def test_greedy_busters_agent():
    agent = GreedyBustersAgent()
    b1 = DiscreteDistribution({(3, 0): 0.9, (0, 3): 0.1})
    moves = [("East", (1, 0)), ("North", (0, 1))]
    assert agent.chooseAction((0, 0), moves, [b1], [JAIL]) == "East"
