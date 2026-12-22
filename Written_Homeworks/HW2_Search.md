# Written Homework 2 — Search & Heuristics (HW2)

Artificial Intelligence — Iran University of Science and Technology (Fall 2020)

---

## 1. Search on a State Space Graph

Given the undirected graph with start state $A$ and goal state $G$:
- Edges: $(A,B)=1$, $(A,C)=4$, $(B,C)=1$, $(B,D)=5$, $(C,D)=3$, $(D,E)=8$, $(D,F)=3$, $(D,G)=9$, $(E,G)=2$, $(F,G)=5$.
- True shortest-path costs to $G$:
  $$h^*(G)=0,\quad h^*(E)=2,\quad h^*(F)=5,\quad h^*(D)=8,\quad h^*(C)=11,\quad h^*(B)=12,\quad h^*(A)=13.$$
- Path costs for the three candidate paths:
  - `A-B-D-G`: $1 + 5 + 9 = 15$ (3 edges)
  - `A-C-D-G`: $4 + 3 + 9 = 16$ (3 edges)
  - `A-B-C-D-F-G`: $1 + 1 + 3 + 3 + 5 = 13$ (5 edges — unique optimal path)

### 1.1 Possible Paths Returned (Graph Search)

| Search Algorithm | A-B-D-G | A-C-D-G | A-B-C-D-F-G | Justification |
| :--- | :---: | :---: | :---: | :--- |
| **Depth-First Search (DFS)** | Yes | Yes | Yes | Depending on successor tie-breaking order, DFS can descend along any of the three simple paths before visiting conflicting nodes. |
| **Breadth-First Search (BFS)** | Yes | Yes | No | Both `A-B-D-G` and `A-C-D-G` have depth 3 (minimum number of edges). `A-B-C-D-F-G` has depth 5 and will never be returned. |
| **Uniform-Cost Search (UCS)** | No | No | Yes | All edge costs are positive; UCS graph search is guaranteed to return the unique minimum-cost path `A-B-C-D-F-G` (cost 13). |
| **A\* Search with $h_1$** | No | No | Yes | $h_1$ is consistent, so A\* graph search is guaranteed to return the unique optimal path `A-B-C-D-F-G`. |
| **A\* Search with $h_2$** | No | No | Yes | Tracing A\* graph search with $h_2$: expand $A$ ($f=10$) $\to$ expand $B$ ($f=1+12=13$) $\to$ expand $C$ via $A$-$B$-$C$ ($f=2+10=12$) $\to$ expand $D$ via $A$-$B$-$C$-$D$ ($f=5+8=13$) $\to$ expand $F$ ($f=8+4.5=12.5$) $\to$ pop $G$ via $A$-$B$-$C$-$D$-$F$-$G$ ($f=13+0=13$). No tie allows another path to be popped earlier. |

---

### 1.2 Heuristic Function Properties ($h_3$)

Fixed values: $h_3(A)=10$, $h_3(C)=9$, $h_3(D)=7$, $h_3(E)=1.5$, $h_3(F)=4.5$, $h_3(G)=0$.

#### 1.2.1 Admissibility of $h_3$
All fixed values already satisfy $0 \le h_3(n) \le h^*(n)$. For $B$, the true shortest path to $G$ is $B \to C \to D \to F \to G$ with cost $h^*(B) = 1 + 3 + 3 + 5 = 12$. Hence:
$$h_3(B) \in [0, 12]$$

#### 1.2.2 Consistency of $h_3$
First verify all edges not incident to $B$:
- $(A,C,4)$: $|10 - 9| = 1 \le 4$
- $(C,D,3)$: $|9 - 7| = 2 \le 3$
- $(D,E,8)$: $|7 - 1.5| = 5.5 \le 8$
- $(D,F,3)$: $|7 - 4.5| = 2.5 \le 3$
- $(D,G,9)$: $|7 - 0| = 7 \le 9$
- $(E,G,2)$: $|1.5 - 0| = 1.5 \le 2$
- $(F,G,5)$: $|4.5 - 0| = 4.5 \le 5$

Now enforce consistency $|h_3(u) - h_3(v)| \le c(u,v)$ for all undirected edges incident to $B$:
- Edge $(A,B)$ with cost $1$: $|10 - h_3(B)| \le 1 \implies 9 \le h_3(B) \le 11$
- Edge $(B,C)$ with cost $1$: $|h_3(B) - 9| \le 1 \implies 8 \le h_3(B) \le 10$
- Edge $(B,D)$ with cost $5$: $|h_3(B) - 7| \le 5 \implies 2 \le h_3(B) \le 12$

Taking the intersection of all three intervals yields:
$$h_3(B) \in [9, 10]$$

#### 1.2.3 Expansion Order $A, C, B, D$ in A\* Graph Search
1. $A$ is expanded first ($f(A) = 0 + 10 = 10$). The frontier becomes:
   - $B$ via $A$-$B$: $f(B) = 1 + h_3(B)$
   - $C$ via $A$-$C$: $f(C) = 4 + 9 = 13$
2. For $C$ to be expanded before $B$, we need $f(C) \le f(B)$, i.e.:
   $$13 \le 1 + h_3(B) \implies h_3(B) \ge 12$$
   (Strictly $h_3(B) > 12$ if independent of tie-breaking.)
3. Expanding $C$ ($g(C) = 4$) pushes $B$ via $A$-$C$-$B$ with $g=5$ (strictly worse than $g=1$) and $D$ via $A$-$C$-$D$ with $f(D) = 7 + 7 = 14$.
4. For $B$ to be expanded before $D$, we need $f(B) \le f(D)$, i.e.:
   $$1 + h_3(B) \le 14 \implies h_3(B) \le 13$$
   (Strictly $h_3(B) < 13$ if independent of tie-breaking.)
5. After expanding $B$ ($g=1$), $D$ is reached via $A$-$B$-$D$ with $g=6$, giving $f(D) = 6 + 7 = 13$, which is the only unexpanded state in the frontier, so $D$ is expanded fourth.

Combining these inequalities:
$$h_3(B) \in (12, 13) \quad (\text{or } [12, 13] \text{ with favorable tie-breaking})$$

---

## 2. $n$-Pacmen Search

### 2.1 State Space
A state is an ordered $n$-tuple of coordinates:
$$s = (p_1, p_2, \dots, p_n) \in \mathcal{M}^n$$
where $\mathcal{M}$ is the set of $M$ non-wall squares in the maze and $p_i = (x_i, y_i)$ is the position of Pacman $i$. No extra information is needed because all moves depend only on current positions and the goal test checks $p_1 = p_2 = \dots = p_n$.

### 2.2 Exact Size of the State Space
Each of the $n$ Pacmen can independently occupy any of the $M$ non-wall squares (multiple Pacmen may share a square), so the exact size is:
$$|S| = M^n$$

### 2.3 Tightest Upper Bound on the Branching Factor
At each step, each Pacman independently has at most $5$ legal moves (North, South, East, West, Stop). Since all $n$ Pacmen move simultaneously, the tightest upper bound on the branching factor is:
$$b_{\max} = 5^n$$

### 2.4 Bound on Nodes Expanded by Uniform-Cost Tree Search
Because the maze is connected and has $M$ open squares, the shortest path between any two squares has length at most $M - 1$. Therefore, all $n$ Pacmen can meet at a single square (for example, the initial position of Pacman 1) in at most $d^* \le M - 1$ time steps. Every action has unit cost $1$, so UCS tree search expands at most all nodes at depths $0, 1, \dots, M - 1$ (or up to $d^*$):
$$N_{\text{expanded}} \le \sum_{k=0}^{M-1} (5^n)^k = \frac{5^{nM} - 1}{5^n - 1} = O\left(5^{n(M-1)}\right)$$
(Equivalently, since Pacmen can meet at the midpoint of any shortest path, $d^* \le \lceil (M-1)/2 \rceil$, giving an even tighter bound $O(5^{n \lceil (M-1)/2 \rceil})$.)

### 2.5 Admissibility and Consistency of Heuristics

#### 2.5.1 $h_1(p_1, \dots, p_n) = \sum_{i=1}^{n}\sum_{j=i+1}^{n} \mathbf{1}[p_i \neq p_j]$
- **Admissible?** **No.** Consider $n = 3$ Pacmen at $(0,0)$, $(0,1)$, and $(0,2)$ on an open corridor. All three can meet at $(0,1)$ in $1$ step ($h^* = 1$), whereas $h_1 = 3 > 1$.
- **Consistent?** **No.** Since $h_1(\text{goal}) = 0$ and consistency implies admissibility, $h_1$ cannot be consistent.

#### 2.5.2 $h_2((x_1, y_1), \dots, (x_n, y_n)) = \frac{1}{2}\max\left\{\max_{i,j}|x_i - x_j|,\; \max_{i,j}|y_i - y_j|\right\}$
- **Consistent?** **Yes.** Consider any single time step transitioning from state $s$ to $s'$ with step cost $1$. Each Pacman can change its $x$-coordinate by at most $1$ and its $y$-coordinate by at most $1$. Therefore, for every pair $(i, j)$:
  $$|x_i - x_j| - |x'_i - x'_j| \le 2 \quad \text{and} \quad |y_i - y_j| - |y'_i - y'_j| \le 2$$
  Taking the maximum over all pairs $(i, j)$ and both axes, and multiplying by $\frac{1}{2}$, we obtain:
  $$h_2(s) - h_2(s') \le \frac{1}{2} \cdot 2 = 1 = c(s, a, s')$$
  Since $h_2(\text{goal}) = 0$, $h_2$ is **consistent**.
- **Admissible?** **Yes.** Every consistent heuristic with $h_2(\text{goal}) = 0$ is automatically admissible.
