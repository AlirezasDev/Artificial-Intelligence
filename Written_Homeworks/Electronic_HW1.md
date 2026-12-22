# Electronic Homework 1 (Gradescope) — Summary & Conceptual Review

Electronic Homework 1 was an online auto-graded Gradescope quiz covering the introductory lectures of Artificial Intelligence (IUST Fall 2020, adapted from UC Berkeley CS188). Below is a structured summary of the core concepts and derivations tested in this quiz.

## 1. Search Problem Formulation

A search problem is defined by four components:
1. **State Space ($S$)**: The minimal representation of the world needed to verify the goal condition and compute successor states.
2. **Initial State ($s_0 \in S$)**: Where the agent starts.
3. **Successor / Transition Function ($\text{Succ}(s, a) \to (s', c)$)**: Maps a state-action pair to the next state and step cost $c \ge 0$.
4. **Goal Test ($G(s) \in \{\text{True}, \text{False}\}$)**: Checks whether $s$ satisfies the objective.

## 2. Uninformed Search Comparison

Let $b$ be the maximum branching factor, $d$ the depth of the shallowest goal, $m$ the maximum depth of the search tree, $C^*$ the optimal solution cost, and $\epsilon > 0$ the minimum edge cost.

| Algorithm | Data Structure | Complete (Tree) | Optimal | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DFS** | LIFO Stack | No (cycles / infinite depth) | No | $O(b^m)$ | $O(bm)$ |
| **BFS** | FIFO Queue | Yes (finite $b$) | Only for unit costs | $O(b^d)$ | $O(b^d)$ |
| **UCS** | Min-Heap on $g(n)$ | Yes ($c \ge \epsilon > 0$) | Yes | $O(b^{\lfloor C^*/\epsilon \rfloor + 1})$ | $O(b^{\lfloor C^*/\epsilon \rfloor + 1})$ |
| **IDS** | Depth-Limited Stack | Yes (finite $b$) | Only for unit costs | $O(b^d)$ | $O(bd)$ |

## 3. Informed Search & Heuristic Properties

- **Admissibility**: $0 \le h(n) \le h^*(n)$ for every state $n$, where $h^*(n)$ is the true minimum cost from $n$ to the nearest goal. Guarantees optimality of **A\* Tree Search**.
- **Consistency (Monotonicity)**: $h(n) \le c(n, a, n') + h(n')$ for every edge $(n, a, n')$, with $h(\text{goal}) = 0$. Guarantees optimality of **A\* Graph Search** and implies admissibility.
- **Dominance**: If $h_1$ and $h_2$ are admissible and $h_2(n) \ge h_1(n)$ for all $n$, then $h_2$ dominates $h_1$ and expands at most as many nodes as $h_1$ (ignoring tie-breaking). Furthermore, $h(n) = \max(h_1(n), h_2(n))$ is also admissible (and consistent if both are consistent).
