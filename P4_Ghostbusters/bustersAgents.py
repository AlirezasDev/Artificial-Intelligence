from inference import manhattan


class GreedyBustersAgent:
    """Moves Pacman toward the most likely living ghost position (CS188 Q4)."""

    def chooseAction(self, pacmanPosition, legalMoves, ghostBeliefs, jailPositions):
        living_targets = []
        for idx, belief in enumerate(ghostBeliefs):
            likely = belief.argMax()
            if likely is not None and likely != jailPositions[idx]:
                living_targets.append(likely)

        if not living_targets:
            return legalMoves[0][0]

        best_action = legalMoves[0][0]
        best_dist = float("inf")
        for action, next_pos in legalMoves:
            d = min(manhattan(next_pos, target) for target in living_targets)
            if d < best_dist:
                best_dist = d
                best_action = action
        return best_action
