# Written Homework 3 — CSPs and Adversarial Search (HW3)

Artificial Intelligence — Iran University of Science and Technology (Fall 2020)

---

## 1. CSP: Futoshiki ($4 \times 4$)

Initial board clues:
- Fixed values (unary constraints): $X_{34} = 3$, $X_{43} = 2$.
- Adjacent inequalities:
  $$X_{11} < X_{12},\quad X_{13} < X_{23},\quad X_{14} < X_{24},\quad X_{22} > X_{32},\quad X_{32} < X_{42}$$

### 1.1 Binary CSP Formulation
- **Variables:** $X_{ij}$ for $i, j \in \{1, 2, 3, 4\}$ (16 variables).
- **Domains:** $D(X_{ij}) = \{1, 2, 3, 4\}$ for all $i, j \in \{1, 2, 3, 4\}$.
- **Unary Constraints:** $X_{34} = 3$ and $X_{43} = 2$.
- **Binary Constraints:**
  1. Row uniqueness: $\forall i \in \{1,2,3,4\},\; \forall j, k \in \{1,2,3,4\}$ with $j \neq k$: $X_{ij} \neq X_{ik}$.
  2. Column uniqueness: $\forall j \in \{1,2,3,4\},\; \forall i, k \in \{1,2,3,4\}$ with $i \neq k$: $X_{ij} \neq X_{kj}$.
  3. Puzzle inequalities:
     $$X_{11} < X_{12},\quad X_{13} < X_{23},\quad X_{14} < X_{24},\quad X_{32} < X_{22},\quad X_{32} < X_{42}.$$

### 1.2 Arc Consistency on Binary Constraints Involving $X_{14}$ and $X_{24}$
After unary constraints, $D(X_{34}) = \{3\}$, while $D(X_{14}) = D(X_{24}) = \{1, 2, 3, 4\}$.
1. Enforce $X_{14} \neq X_{34}$ and $X_{24} \neq X_{34}$:
   $$D(X_{14}) = \{1, 2, 4\},\quad D(X_{24}) = \{1, 2, 4\}.$$
2. Enforce $X_{14} < X_{24}$:
   - From $X_{14} \to X_{24}$: value $4 \in D(X_{14})$ has no strictly larger value in $D(X_{24})$, so remove $4$: $D(X_{14}) = \{1, 2\}$.
   - From $X_{24} \to X_{14}$: value $1 \in D(X_{24})$ has no strictly smaller value in $D(X_{14})$, so remove $1$: $D(X_{24}) = \{2, 4\}$.

Resulting domains:
$$D(X_{14}) = \{1, 2\},\qquad D(X_{24}) = \{2, 4\}.$$

### 1.3 Maximum Possible Domain Size After Full Arc Consistency
Consider the least constrained cells, such as $X_{21}$ (row 2 has no fixed values, column 1 has no fixed values, and $X_{21}$ is not adjacent to any inequality). Every neighbor of $X_{21}$ has at least two values left in its domain, so every value in $\{1, 2, 3, 4\}$ always has a valid support for every `!=` arc. Thus $D(X_{21}) = \{1, 2, 3, 4\}$, and the maximum domain size is **4**.

### 1.4 Maximum Possible Domain Size for a Variable Adjacent to an Inequality
Any variable adjacent to an inequality $A < B$ loses at least one value: $A$ cannot be $4$ (since no value in $\{1,2,3,4\}$ is strictly greater than $4$), and $B$ cannot be $1$ (since no value is strictly smaller than $1$). For example, $X_{11}$ (only constrained by $X_{11} < X_{12}$ and `!=` with non-singleton neighbors) retains $\{1, 2, 3\}$, and $X_{12}$ retains $\{2, 3, 4\}$. Thus the maximum domain size is **3**.

### 1.5 Does Arc Consistency Deduce $X_{32} = 1$?
**No.** In column 2, after arc consistency:
- $X_{12} > X_{11} \implies D(X_{12}) = \{2, 3, 4\}$
- $X_{22} > X_{32} \implies D(X_{22}) = \{2, 3, 4\}$
- $X_{42} > X_{32} \implies D(X_{42}) = \{2, 3, 4\}$ (note $X_{43}=2$ removes $2$ from $X_{42}$, leaving $\{3, 4\}$)
- $X_{32} < X_{22}$ and $X_{32} < X_{42}$ and $X_{32} \neq X_{34}=3 \implies D(X_{32}) = \{1, 2\}$

Now check $X_{32} = 2$ against every binary constraint on $X_{32}$:
- $X_{32} < X_{22}$ is supported by $X_{22} = 3$ (or $4$).
- $X_{32} < X_{42}$ is supported by $X_{42} = 3$ (or $4$).
- $X_{32} \neq X_{12}$ is supported by $X_{12} = 3$ (or $4$).
- All row-3 `!=` arcs have support.

Because arc consistency only checks **pairwise** consistency (binary constraints) and does not reason globally over all 4 cells of column 2 simultaneously (the pigeonhole / `AllDiff` fact that value $1$ must appear somewhere in column 2), it cannot prune $2$ from $D(X_{32})$.

---

## 2. CSPs: Properties

- **2.1** **True.** AC-3 always converges to the unique maximal arc-consistent sub-domain regardless of queue order.
- **2.2** **$O(d^n)$.** In the worst case, backtracking explores the entire search tree of $n$ variables with domain size $d$.
- **2.3** **$O(d^n)$.** Arc consistency, MRV, and LCV dramatically prune in practice, but worst-case CSP solving remains NP-complete ($O(d^n)$ backtracks).
- **2.4** **$0$.** For a tree-structured CSP, running directional arc consistency from leaves to root and assigning variables in topological order guarantees a solution (if one exists) with **zero backtracks**.
- **2.5 Constraint Graph Strategy (Cutset Conditioning):**
  Assign a value to the single central hub variable (a cycle cutset of size $1$), which breaks all cycles and decomposes the remaining graph into four independent tree-structured (chain) subproblems. Solve each remaining tree-structured CSP in $O(n d^2)$ time without backtracking, repeating for each of the $d$ values of the central variable for a total runtime of $O(n d^3)$.

---

## 3. One Wish Pacman

### 3.1 Power Search

#### (i) Filled $(u, v)$ Values in the Game Tree
Leaves (left to right): `(-3,-3)`, `(5,5)`, `(4,4)`, `(-1,-1)`, `(3,3)`, `(4,4)`, `(2,2)`, `(0,0)`.

- **Ghost 2 (Min layer, depth 2):**
  - Node 1 (children `-3, 5`): $u = \min(-3, 5) = -3$, $v = \max(-3, 5) = 5 \implies \mathbf{(-3, 5)}$
  - Node 2 (children `4, -1`): $u = \min(4, -1) = -1$, $v = \max(4, -1) = 4 \implies \mathbf{(-1, 4)}$
  - Node 3 (children `3, 4`): $u = \min(3, 4) = 3$, $v = \max(3, 4) = 4 \implies \mathbf{(3, 4)}$
  - Node 4 (children `2, 0`): $u = \min(2, 0) = 0$, $v = \max(2, 0) = 2 \implies \mathbf{(0, 2)}$

- **Ghost 1 (Min layer, depth 1):**
  - Left node (children `(-3,5)`, `(-1,4)`):
    - $u = \min(-3, -1) = -3$
    - $v = \max(\max(-3, -1), \min(5, 4)) = \max(-1, 4) = 4 \implies \mathbf{(-3, 4)}$
  - Right node (children `(3,4)`, `(0,2)`):
    - $u = \min(3, 0) = 0$
    - $v = \max(\max(3, 0), \min(4, 2)) = \max(3, 2) = 3 \implies \mathbf{(0, 3)}$

- **Pacman (Max root, depth 0):**
  - Children `(-3,4)`, `(0,3)`:
    - $u = \max(-3, 0) = 0$
    - $v = \max(4, 3) = 4 \implies \mathbf{(0, 4)}$

#### (ii) Completing `MIN-VALUE(state)` for Power Search
At a ghost (Min) node:
- If the power is not used in this subtree, the ghost minimizes $u'$:
  $$u \leftarrow \min(uList)$$
- If the power is used once in this subtree, Pacman chooses the better of two options: (1) use the power right now on this ghost, forcing it to pick $\max(uList)$, or (2) save the power for a deeper ghost, in which case this ghost picks the child with the smallest $v'$ ($\min(vList)$):
  $$v \leftarrow \max(\max(uList),\; \min(vList))$$

---

### 3.2 Weak-Power Search

#### (i) Filled $(u, v)$ Values in the Game Tree
Leaves (left to right): `(-3,-3)`, `(5,5)`, `(4,4)`, `(-1,-1)`, `(3,3)`, `(4,4)`, `(2,2)`, `(0,0)`.

- **Ghost 2 (Min layer, depth 2):**
  - Node 1: $u = \min(-3, 5) = -3$, $v = \frac{-3 + 5}{2} = 1 \implies \mathbf{(-3, 1)}$
  - Node 2: $u = \min(4, -1) = -1$, $v = \frac{4 + (-1)}{2} = 1.5 \implies \mathbf{(-1, 1.5)}$
  - Node 3: $u = \min(3, 4) = 3$, $v = \frac{3 + 4}{2} = 3.5 \implies \mathbf{(3, 3.5)}$
  - Node 4: $u = \min(2, 0) = 0$, $v = \frac{2 + 0}{2} = 1 \implies \mathbf{(0, 1)}$

- **Ghost 1 (Min layer, depth 1):**
  - Left node (children `(-3,1)`, `(-1,1.5)`):
    - $u = \min(-3, -1) = -3$
    - $v = \max(\text{average}(-3, -1),\; \min(1, 1.5)) = \max(-2, 1) = 1 \implies \mathbf{(-3, 1)}$
  - Right node (children `(3,3.5)`, `(0,1)`):
    - $u = \min(3, 0) = 0$
    - $v = \max(\text{average}(3, 0),\; \min(3.5, 1)) = \max(1.5, 1) = 1.5 \implies \mathbf{(0, 1.5)}$

- **Pacman (Max root, depth 0):**
  - Children `(-3,1)`, `(0,1.5)`:
    - $u = \max(-3, 0) = 0$
    - $v = \max(1, 1.5) = 1.5 \implies \mathbf{(0, 1.5)}$

#### (ii) Completing `MIN-VALUE(state)` for Weak-Power Search
$$u \leftarrow \min(uList)$$
$$v \leftarrow \max(\text{average}(uList),\; \min(vList))$$
