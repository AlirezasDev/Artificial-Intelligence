class GridworldMDP:
    """Standard CS188 stochastic Gridworld MDP."""

    def __init__(self, grid, livingReward=0.0, noise=0.2):
        self.grid = grid  # list of rows (top to bottom)
        self.height = len(grid)
        self.width = len(grid[0])
        self.livingReward = livingReward
        self.noise = noise
        self.terminalState = "TERMINAL_STATE"

    def getStates(self):
        states = [self.terminalState]
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] != "#":
                    states.append((x, y))
        return states

    def isTerminal(self, state):
        return state == self.terminalState

    def getPossibleActions(self, state):
        if state == self.terminalState:
            return ()
        x, y = state
        if isinstance(self.grid[y][x], (int, float)):
            return ("exit",)
        return ("north", "west", "south", "east")

    def getTransitionStatesAndProbs(self, state, action):
        if state == self.terminalState:
            return []
        x, y = state
        cell = self.grid[y][x]
        if isinstance(cell, (int, float)):
            return [(self.terminalState, 1.0)]

        deltas = {
            "north": (0, -1),
            "south": (0, 1),
            "east": (1, 0),
            "west": (-1, 0),
        }
        perp = {
            "north": ("west", "east"),
            "south": ("east", "west"),
            "east": ("north", "south"),
            "west": ("south", "north"),
        }

        def move(act):
            dx, dy = deltas[act]
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height and self.grid[ny][nx] != "#":
                return (nx, ny)
            return (x, y)

        outcomes = {}
        for act, prob in [
            (action, 1.0 - self.noise),
            (perp[action][0], self.noise / 2.0),
            (perp[action][1], self.noise / 2.0),
        ]:
            if prob > 0:
                nxt = move(act)
                outcomes[nxt] = outcomes.get(nxt, 0.0) + prob
        return list(outcomes.items())

    def getReward(self, state, action, nextState):
        if state == self.terminalState:
            return 0.0
        x, y = state
        cell = self.grid[y][x]
        if isinstance(cell, (int, float)):
            return float(cell)
        return float(self.livingReward)
