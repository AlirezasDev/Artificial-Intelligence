import search
import searchAgents
import util


def build_box_walls(width, height, extra_walls=()):
    walls = set(extra_walls)
    for x in range(width):
        walls.add((x, 0))
        walls.add((x, height - 1))
    for y in range(height):
        walls.add((0, y))
        walls.add((width - 1, y))
    return walls


def test_dfs_bfs_ucs_astar():
    walls = build_box_walls(7, 7, extra_walls=[(3, 1), (3, 2), (3, 3), (3, 4)])
    prob = searchAgents.PositionSearchProblem(walls, (1, 1), (5, 1))

    dfs_path = search.depthFirstSearch(prob)
    bfs_path = search.breadthFirstSearch(prob)
    ucs_path = search.uniformCostSearch(prob)
    astar_path = search.aStarSearch(prob, lambda s, p: util.manhattanDistance(s, p.goal))

    assert len(dfs_path) >= len(bfs_path)
    assert len(bfs_path) == 12
    assert len(ucs_path) == 12
    assert len(astar_path) == 12


def test_corners_problem_and_heuristic():
    walls = build_box_walls(7, 7, extra_walls=[(3, 2), (3, 3), (3, 4)])
    corners = [(1, 1), (1, 5), (5, 1), (5, 5)]
    prob = searchAgents.CornersProblem(walls, (2, 2), corners)

    bfs_path = search.breadthFirstSearch(prob)
    bfs_expanded = prob._expanded

    prob2 = searchAgents.CornersProblem(walls, (2, 2), corners)
    astar_path = search.aStarSearch(prob2, searchAgents.cornersHeuristic)
    astar_expanded = prob2._expanded

    assert len(astar_path) == len(bfs_path)
    assert astar_expanded < bfs_expanded


def test_food_search_and_closest_dot():
    walls = build_box_walls(6, 6, extra_walls=[(2, 2), (3, 2)])
    foods = [(1, 4), (4, 4), (4, 1)]
    prob = searchAgents.FoodSearchProblem(walls, (1, 1), foods)

    opt_path = search.aStarSearch(prob, searchAgents.foodHeuristic)
    greedy_path = searchAgents.findPathToClosestDot(walls, (1, 1), foods)

    assert len(opt_path) == 9
    assert len(greedy_path) >= len(opt_path)
