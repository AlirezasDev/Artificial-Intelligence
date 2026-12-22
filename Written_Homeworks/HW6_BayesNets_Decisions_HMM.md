# Written Homework 6 — Bayes' Nets, Decision Networks, and HMMs (HW6)

Artificial Intelligence — Iran University of Science and Technology (Fall 2020)

---

## 1. Bayes' Nets

### 1.1 Bayes' Nets and Joint Distributions

1. **Joint distribution of the given Bayes' Net** ($A \to C, A \to D, B \to C, B \to D, C \to E, D \to E$):
   $$P(A, B, C, D, E) = P(A)\,P(B)\,P(C \mid A, B)\,P(D \mid A, B)\,P(E \mid C, D)$$

2. **Bayes' Net for $P(A)\,P(B)\,P(C \mid A, B)\,P(D \mid C)\,P(E \mid B, C)$:**
   - Nodes: $A, B, C, D, E$.
   - Directed edges: $A \to C$, $B \to C$, $C \to D$, $B \to E$, $C \to E$.

3. **Validity of factor products as a joint distribution over $A, B, C, D$:**
   - $P(A)P(B)P(C \mid A)P(C \mid B)P(D \mid E)$: **False** ($C$ is conditioned on twice, and an extraneous variable $E$ appears).
   - $P(A)P(B \mid A)P(C)P(D \mid B, C)$: **True** (acyclic DAG with every variable in $\{A, B, C, D\}$ appearing as the left-hand side exactly once).
   - $P(A)P(B \mid A)P(C)P(C \mid A)P(D)$: **False** ($C$ appears twice on the left-hand side).
   - $P(A \mid B)P(B \mid C)P(C \mid D)P(D \mid A)$: **False** (contains a directed cycle $A \leftarrow B \leftarrow C \leftarrow D \leftarrow A$).

4. **Single missing factor to form a valid joint distribution:**
   - $P(A)P(B \mid A)P(C \mid A)P(E \mid B, C, D)$: multiply by **$P(D)$** (or any $P(D \mid S)$ with $S \subseteq \{A, B, C\}$).
   - $P(D)P(B)P(C \mid D, B)P(E \mid C, D, A)$: multiply by **$P(A)$** (or any $P(A \mid S)$ with $S \subseteq \{B, C, D\}$).

---

### 1.2 Bayes' Nets Representation and Probability

Network: $G \to A$, $A \to S$, $B \to S$.
CPTs: $P(+g)=0.1$, $P(+a \mid +g)=1.0$, $P(+a \mid -g)=0.1$, $P(+b)=0.4$, $P(+s \mid +a, +b)=1.0$.

1. **Joint entry:**
   $$P(+g, +a, +b, +s) = P(+g)\,P(+a \mid +g)\,P(+b)\,P(+s \mid +a, +b) = 0.1 \times 1.0 \times 0.4 \times 1.0 = 0.04$$

2. **Marginal $P(+a)$:**
   $$P(+a) = P(+g)\,P(+a \mid +g) + P(-g)\,P(+a \mid -g) = (0.1)(1.0) + (0.9)(0.1) = 0.19$$

3. **Conditional $P(+a \mid +b)$:**
   Because the collider $S$ is unobserved, $A$ and $B$ are d-separated ($A \perp B$). Therefore:
   $$P(+a \mid +b) = P(+a) = 0.19$$

---

## 2. Bayes' Net Sampling

Network: $A \to C$, $B \to C$, $C \to D$.
CPTs: $P(+a) = 0.1$, $P(+b) = 0.7$, $P(+d \mid +c) = 0.5$, $P(+d \mid -c) = 0.8$.

### 2.1 Rejection Sampling with Evidence $A = +a$
In rejection sampling, samples are drawn from the prior and rejected whenever they disagree with the evidence. Since $P(A = +a) = 0.1$, the expected fraction of rejected samples is:
$$P(A = -a) = 1 - 0.1 = 0.9 \quad (\mathbf{90\%})$$

### 2.2 Likelihood Weighting with Evidence $A = +a, D = +d$
Under likelihood weighting, evidence variables are fixed to their observed values and each sample $(+a, b, c, +d)$ is assigned weight:
$$w = P(A = +a) \cdot P(D = +d \mid C = c)$$
- For any sample with $C = +c$: $w = 0.1 \times 0.5 = 0.05$.
- For any sample with $C = -c$: $w = 0.1 \times 0.8 = 0.08$.

*(Note: the sample list box in the distributed PDF was left blank; the exact weighting formula above applies directly to any generated sample set.)*

### 2.3 Estimating $P(-b \mid +a, +d)$
Given weighted samples $\{(s^{(m)}, w^{(m)})\}_{m=1}^{M}$ from Section 2.2:
$$\hat{P}(-b \mid +a, +d) = \frac{\sum_{m:\, b^{(m)} = -b} w^{(m)}}{\sum_{m=1}^{M} w^{(m)}}$$

### 2.4 Matching Sampling Algorithms to Queries
- **Query $P(C \mid +a)$ $\to$ Likelihood Weighting:**
  Because $A$ is a root node (upstream of $C$), fixing $A = +a$ means every downstream variable ($B, C, D$) is sampled directly from the exact conditional distribution given $A = +a$, and every sample receives the identical weight $P(+a) = 0.1$. Thus likelihood weighting achieves zero weight-variance (exact independent sampling from the posterior).
- **Query $P(C \mid +d)$ $\to$ Gibbs Sampling:**
  Because $D$ is a leaf node (downstream of $C$), likelihood weighting samples $A, B, C$ from the prior without taking $D = +d$ into account, leading to high variance when sample counts are small. Gibbs sampling conditions on $D = +d$ through $C$'s Markov blanket at every iteration, guiding samples toward high-posterior regions.

---

## 3. Decision Networks

### 3.1 Maximum Expected Utility (MEU)
Prior: $P(+h) = 0.5$, $P(-h) = 0.5$.
Utilities: $U(+h, \text{accept}) = 100$, $U(-h, \text{accept}) = -100$, $U(+h, \text{decline}) = -30$, $U(-h, \text{decline}) = 50$.

- $EU(\text{accept}) = 0.5(100) + 0.5(-100) = \mathbf{0}$
- $EU(\text{decline}) = 0.5(-30) + 0.5(50) = \mathbf{10}$
- $MEU(\{\}) = \max(0, 10) = \mathbf{10}$
- Action achieving $MEU(\{\})$: **`decline`**

### 3.2 VPI Relationships

#### 3.2.1 Perfect Fortune Tellers ($P(O_n = h \mid H = h) = 1$)
- **Guaranteed True:**
  - $\text{VPI}(O_i) = \text{VPI}(O_j)$ where $i \neq j$ (all tellers are identically distributed).
- **False:**
  - $\text{VPI}(O_1, O_2) \ge \text{VPI}(O_1) + \text{VPI}(O_2)$ (since $O_1$ already determines $H$, $\text{VPI}(O_1, O_2) = \text{VPI}(O_1) = 65 < 130$).
  - $\text{VPI}(O_3 \mid O_2, O_1) > \text{VPI}(O_2 \mid O_1)$ (both are $0$).
  - $\text{VPI}(H) > \text{VPI}(O_1, \dots, O_N)$ (both equal $65$).

#### 3.2.2 Noisy Fortune Tellers ($P(O_n = +h \mid +h) = 0.8$, $P(O_n = -h \mid -h) = 0.5$)
- **Guaranteed True:**
  - $\text{VPI}(O_i) = \text{VPI}(O_j)$ where $i \neq j$ (by symmetry).
  - $\text{VPI}(H) > \text{VPI}(O_1, O_2, \dots, O_N)$ (any finite number of noisy observations leaves residual uncertainty about $H$, so knowing $H$ directly yields strictly higher expected utility).

#### 3.2.3 Mood-Dependent Fortune Tellers ($P(M_n = +m) = 0.8$)
- **Guaranteed True:**
  - $\forall i,\; \text{VPI}(M_i \mid O_i) > 0$ (given $O_i$ alone, $H$ is only known with $80\%$ accuracy; observing $M_i$ as well reveals $H$ with $100\%$ certainty and strictly increases MEU).
  - $\forall i,\; \text{VPI}(H) = \text{VPI}(M_i, O_i)$ (the pair $(M_i, O_i)$ deterministically specifies $H$, so it has the exact same value of information as $H$ itself).
- **False:** $\text{VPI}(M_1) > 0$ and $\text{VPI}(M_1, \dots, M_N) > \text{VPI}(M_1)$ (without $O_i$, moods are independent of $H$, so all these VPIs are $0$).

---

## 4. HMM: Where is the Car?

Modified HMM with state $X_t$ and two conditionally independent observations $S_t$ and $G_t$ given $X_t$.

### Dynamics Update
$$P(x_t \mid s_{1:t-1}, g_{1:t-1}) = \underbrace{1}_{\text{(i)}} \cdot \underbrace{\sum_{x_{t-1}}}_{\text{(ii)}} \underbrace{P(x_t \mid x_{t-1})}_{\text{(iii)}} P(x_{t-1} \mid s_{1:t-1}, g_{1:t-1})$$

- **(i)** $1$
- **(ii)** $\sum_{x_{t-1}}$
- **(iii)** $P(x_t \mid x_{t-1})$

### Observation Update
$$P(x_t \mid s_{1:t}, g_{1:t}) = \underbrace{\frac{1}{P(s_t, g_t \mid s_{1:t-1}, g_{1:t-1})}}_{\text{(iv)}} \cdot \underbrace{1}_{\text{(v)}} \cdot \underbrace{P(s_t \mid x_t)\,P(g_t \mid x_t)}_{\text{(vi)}} P(x_t \mid s_{1:t-1}, g_{1:t-1})$$

- **(iv)** $\dfrac{1}{P(s_t, g_t \mid s_{1:t-1}, g_{1:t-1})}$
- **(v)** $1$
- **(vi)** $P(s_t \mid x_t)\,P(g_t \mid x_t)$
