import search
import util


DIRECTIONS = {
    "North": (0, 1),
    "South": (0, -1),
    "East": (1, 0),
    "West": (-1, 0),
}


class PositionSearchProblem(search.SearchProblem):
    def __init__(self, walls, start, goal, costFn=lambda pos: 1):
        self.walls = walls
        self.start = start
        self.goal = goal
        self.costFn = costFn
        self._expanded = 0

    def getStartState(self):
        return self.start

    def isGoalState(self, state):
        return state == self.goal

    def getSuccessors(self, state):
        self._expanded += 1
        successors = []
        x, y = state
        for action, (dx, dy) in DIRECTIONS.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) not in self.walls:
                successors.append(((nx, ny), action, self.costFn((nx, ny))))
        return successors

    def getCostOfActions(self, actions):
        x, y = self.start
        cost = 0
        for action in actions:
            dx, dy = DIRECTIONS[action]
            x, y = x + dx, y + dy
            if (x, y) in self.walls:
                return 999999
            cost += self.costFn((x, y))
        return cost


class CornersProblem(search.SearchProblem):
    def __init__(self, walls, start, corners):
        self.walls = walls
        self.startingPosition = start
        self.corners = tuple(corners)
        self._expanded = 0

    def getStartState(self):
        visited = tuple(c == self.startingPosition for c in self.corners)
        return (self.startingPosition, visited)

    def isGoalState(self, state):
        _, visited = state
        return all(visited)

    def getSuccessors(self, state):
        self._expanded += 1
        (x, y), visited = state
        successors = []
        for action, (dx, dy) in DIRECTIONS.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) not in self.walls:
                next_visited = tuple(
                    visited[i] or (nx, ny) == self.corners[i]
                    for i in range(len(self.corners))
                )
                successors.append((((nx, ny), next_visited), action, 1))
        return successors

    def getCostOfActions(self, actions):
        x, y = self.startingPosition
        for action in actions:
            dx, dy = DIRECTIONS[action]
            x, y = x + dx, y + dy
            if (x, y) in self.walls:
                return 999999
        return len(actions)


def cornersHeuristic(state, problem):
    """Admissible and consistent heuristic using MST over unvisited corners."""
    pos, visited = state
    remaining = [problem.corners[i] for i, v in enumerate(visited) if not v]
    if not remaining:
        return 0

    # Prim's MST over {pos} U remaining under Manhattan distance (lower bound on any tour)
    nodes = [pos] + remaining
    n = len(nodes)
    in_tree = [False] * n
    min_edge = [float("inf")] * n
    min_edge[0] = 0
    total = 0

    for _ in range(n):
        u = min((i for i in range(n) if not in_tree[i]), key=lambda i: min_edge[i])
        in_tree[u] = True
        total += min_edge[u]
        for v in range(n):
            if not in_tree[v]:
                d = util.manhattanDistance(nodes[u], nodes[v])
                if d < min_edge[v]:
                    min_edge[v] = d
    return total


class FoodSearchProblem(search.SearchProblem):
    def __init__(self, walls, start, food_positions):
        self.walls = walls
        self.start = (start, frozenset(food_positions))
        self.heuristicInfo = {}
        self._expanded = 0

    def getStartState(self):
        return self.start

    def isGoalState(self, state):
        return len(state[1]) == 0

    def getSuccessors(self, state):
        self._expanded += 1
        (x, y), food = state
        successors = []
        for action, (dx, dy) in DIRECTIONS.items():
            nx, ny = x + dx, y + dy
            if (nx, ny) not in self.walls:
                next_food = food - {(nx, ny)}
                successors.append((((nx, ny), next_food), action, 1))
        return successors


def mazeDistance(p1, p2, walls, cache):
    key = (p1, p2) if p1 <= p2 else (p2, p1)
    if key in cache:
        return cache[key]
    prob = PositionSearchProblem(walls, p1, p2)
    dist = len(search.breadthFirstSearch(prob))
    cache[key] = dist
    return dist


def foodHeuristic(state, problem):
    """Consistent heuristic: maximum exact maze distance from current position to any remaining food."""
    pos, food = state
    if not food:
        return 0
    cache = problem.heuristicInfo.setdefault("maze_dist", {})
    return max(mazeDistance(pos, f, problem.walls, cache) for f in food)


def findPathToClosestDot(walls, start, food_positions):
    """Greedy suboptimal search: repeatedly BFS to the closest remaining dot."""
    remaining = set(food_positions)
    pos = start
    full_path = []

    while remaining:
        fringe = util.Queue()
        fringe.push((pos, []))
        visited = {pos}
        found = None
        while not fringe.isEmpty():
            cur, path = fringe.pop()
            if cur in remaining:
                found = (cur, path)
                break
            x, y = cur
            for action, (dx, dy) in DIRECTIONS.items():
                nxt = (x + dx, y + dy)
                if nxt not in walls and nxt not in visited:
                    visited.add(nxt)
                    fringe.push((nxt, path + [action]))
        if found is None:
            break
        pos, seg = found
        remaining.remove(pos)
        full_path.extend(seg)
    return full_path
