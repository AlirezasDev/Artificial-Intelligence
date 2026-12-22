# Artificial Intelligence

Coursework, programming projects, and written homework solutions for **Artificial Intelligence** (Fall 2020, Iran University of Science and Technology — Dr. Sauleh Eetemadi & Dr. Mohammad Taher Pilehvar, adapted from UC Berkeley CS188).

## Repository Structure

| Directory | Description | Language / Stack |
| :--- | :--- | :--- |
| `A1_Intro/` | Introductory C# submission pipeline (`Q1Add`) with `TestCommon` and MSTest suite | C# (.NET 8) |
| `P0_Tutorial/` | CS188 Project 0: Python tutorial (`addition`, `buyLotsOfFruit`, `shopSmart`) | Python 3 |
| `P1_Search/` | CS188 Project 1: DFS, BFS, UCS, A\*, CornersProblem & heuristic, FoodSearchProblem & heuristic, ClosestDotSearchAgent | Python 3 |
| `P3_Reinforcement/` | CS188 Project 3: Value Iteration, Asynchronous & Prioritized Sweeping Value Iteration, Q-Learning, Approximate Q-Learning, MDP analysis | Python 3 |
| `P4_Ghostbusters/` | CS188 Project 4: DiscreteDistribution, Exact Inference, Particle Filter, Joint Particle Filter, Greedy Busters Agent | Python 3 |
| `Written_Homeworks/` | Complete Markdown + LaTeX solutions for Electronic HW1 and Written Homeworks HW1 through HW7 | Markdown / LaTeX |

## Running the Tests

### Python Projects (P0, P1, P3, P4)
```bash
python -m pytest -v
```

### C# Introductory Assignment (A1_Intro)
```bash
dotnet test A1_Intro/A1_Intro.sln
```
