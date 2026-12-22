import util


class SearchProblem:
    def getStartState(self):
        raise NotImplementedError

    def isGoalState(self, state):
        raise NotImplementedError

    def getSuccessors(self, state):
        raise NotImplementedError

    def getCostOfActions(self, actions):
        raise NotImplementedError


def depthFirstSearch(problem):
    fringe = util.Stack()
    fringe.push((problem.getStartState(), []))
    visited = set()

    while not fringe.isEmpty():
        state, path = fringe.pop()
        if problem.isGoalState(state):
            return path
        if state in visited:
            continue
        visited.add(state)
        for next_state, action, _ in problem.getSuccessors(state):
            if next_state not in visited:
                fringe.push((next_state, path + [action]))
    return []


def breadthFirstSearch(problem):
    fringe = util.Queue()
    start = problem.getStartState()
    fringe.push((start, []))
    visited = {start}

    while not fringe.isEmpty():
        state, path = fringe.pop()
        if problem.isGoalState(state):
            return path
        for next_state, action, _ in problem.getSuccessors(state):
            if next_state not in visited:
                visited.add(next_state)
                fringe.push((next_state, path + [action]))
    return []


def uniformCostSearch(problem):
    return aStarSearch(problem, heuristic=nullHeuristic)


def nullHeuristic(state, problem=None):
    return 0


def aStarSearch(problem, heuristic=nullHeuristic):
    fringe = util.PriorityQueue()
    start = problem.getStartState()
    fringe.push((start, [], 0), heuristic(start, problem))
    best_cost = {start: 0}

    while not fringe.isEmpty():
        state, path, cost = fringe.pop()
        if cost > best_cost.get(state, float("inf")):
            continue
        if problem.isGoalState(state):
            return path
        for next_state, action, step_cost in problem.getSuccessors(state):
            new_cost = cost + step_cost
            if new_cost < best_cost.get(next_state, float("inf")):
                best_cost[next_state] = new_cost
                priority = new_cost + heuristic(next_state, problem)
                fringe.push((next_state, path + [action], new_cost), priority)
    return []


dfs = depthFirstSearch
bfs = breadthFirstSearch
ucs = uniformCostSearch
astar = aStarSearch
