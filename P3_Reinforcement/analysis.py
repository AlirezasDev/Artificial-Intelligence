"""CS188 Project 3 policy analysis parameter settings (Q2, Q3a-Q3e, Q8)."""


def question2():
    # Bridge crossing: remove noise so agent safely crosses bridge
    answerDiscount = 0.9
    answerNoise = 0.0
    return answerDiscount, answerNoise


def question3a():
    # Prefer close exit (+1), risking cliff (-10)
    return 0.2, 0.0, 0.0


def question3b():
    # Prefer close exit (+1), avoiding cliff (-10)
    return 0.2, 0.2, 0.0


def question3c():
    # Prefer distant exit (+10), risking cliff (-10)
    return 0.9, 0.0, 0.0


def question3d():
    # Prefer distant exit (+10), avoiding cliff (-10)
    return 0.9, 0.2, 0.0


def question3e():
    # Avoid both exits and cliff (never terminate)
    return 0.9, 0.0, 10.0


def question8():
    # Bridge crossing in 50 episodes of Q-learning is not reliably solvable
    return "NOT POSSIBLE"
