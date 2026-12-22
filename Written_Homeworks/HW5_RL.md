# Written Homework 5 — Reinforcement Learning (HW5)

Artificial Intelligence — Iran University of Science and Technology (Fall 2020)

---

## 1. Reinforcement Learning

Observed experience sequence ($\gamma = 0.5$, $\alpha = 0.5$, all $Q(s, a) = 0$ initially):

| $t$ | $s_t$ | $a_t$ | $s_{t+1}$ | $r_t$ |
| :---: | :---: | :---: | :---: | :---: |
| 0 | A | Down | B | 2 |
| 1 | B | Down | B | -4 |
| 2 | B | Up | B | 0 |
| 3 | B | Up | A | 3 |
| 4 | A | Up | A | -1 |

### 1.1 Q-Learning Updates

Update rule:
$$Q(s_t, a_t) \leftarrow (1 - \alpha) Q(s_t, a_t) + \alpha \left(r_t + \gamma \max_{a'} Q(s_{t+1}, a')\right)$$

Step-by-step trace:
- **$t = 0$** $(A, \text{Down}, B, 2)$:
  $$Q(A, \text{Down}) \leftarrow 0.5(0) + 0.5(2 + 0.5 \cdot 0) = 1.0$$
- **$t = 1$** $(B, \text{Down}, B, -4)$:
  $$Q(B, \text{Down}) \leftarrow 0.5(0) + 0.5(-4 + 0.5 \cdot 0) = -2.0$$
- **$t = 2$** $(B, \text{Up}, B, 0)$:
  $$Q(B, \text{Up}) \leftarrow 0.5(0) + 0.5\big(0 + 0.5 \cdot \max(0, -2)\big) = 0.0$$
- **$t = 3$** $(B, \text{Up}, A, 3)$:
  $$Q(B, \text{Up}) \leftarrow 0.5(0) + 0.5\big(3 + 0.5 \cdot \max(1.0, 0)\big) = 0.5(3.5) = 1.75$$
- **$t = 4$** $(A, \text{Up}, A, -1)$:
  $$Q(A, \text{Up}) \leftarrow 0.5(0) + 0.5\big(-1 + 0.5 \cdot \max(1.0, 0)\big) = 0.5(-0.5) = -0.25$$

Final requested values:
$$Q(A, \text{Down}) = 1,\qquad Q(B, \text{Up}) = 1.75$$

---

### 1.2 Model-Based RL Estimates

From the 5 transitions:
- $(A, \text{Up})$ is observed once ($t=4$: $A \to A$ with $r = -1$).
- $(B, \text{Up})$ is observed twice ($t=2$: $B \to B$ with $r = 0$, and $t=3$: $B \to A$ with $r = 3$).

Therefore:
- $\hat{T}(A, \text{Up}, A) = 1$, $\hat{T}(A, \text{Up}, B) = 0$, $\hat{T}(B, \text{Up}, A) = 0.5$, $\hat{T}(B, \text{Up}, B) = 0.5$
- $\hat{R}(A, \text{Up}, A) = -1$, $\hat{R}(A, \text{Up}, B) = \text{n/a}$, $\hat{R}(B, \text{Up}, A) = 3$, $\hat{R}(B, \text{Up}, B) = 0$

---

### 1.3 Decoupled Empirical MDP

Given $\gamma = 0.5$ and:
- $(A, \text{Up}) \to A$ with prob $1$, $\hat{R} = 10$
- $(A, \text{Down}) \to A$ with prob $0.5$ ($\hat{R} = 2$), $B$ with prob $0.5$ ($\hat{R} = 2$)
- $(B, \text{Up}) \to A$ with prob $1$, $\hat{R} = -5$
- $(B, \text{Down}) \to B$ with prob $1$, $\hat{R} = 8$

#### 1.3.1 Optimal Policy $\hat{\pi}^*$ and Values $\hat{V}^*$
- In state $A$, always taking `Up` yields an infinite geometric series of $+10$ rewards:
  $$\hat{V}(A) = \sum_{k=0}^{\infty} 10 \cdot (0.5)^k = \frac{10}{1 - 0.5} = 20$$
  Taking `Down` gives at most $2 + 0.5 \cdot 20 = 12 < 20$, so $\hat{\pi}^*(A) = \text{Up}$ and $\hat{V}^*(A) = 20$.
- In state $B$:
  - Taking `Down` stays in $B$ with reward $8$ forever: $\frac{8}{1 - 0.5} = 16$.
  - Taking `Up` transitions to $A$ with reward $-5$: $-5 + 0.5(20) = 5 < 16$.
  Hence $\hat{\pi}^*(B) = \text{Down}$ and $\hat{V}^*(B) = 16$.

$$\hat{\pi}^*(A) = \text{Up},\quad \hat{\pi}^*(B) = \text{Down},\quad \hat{V}^*(A) = 20,\quad \hat{V}^*(B) = 16$$

#### 1.3.2 Repeatedly Feeding the Fixed Experience Sequence into Q-Learning
- **Answer:** **1) the values found above, $\hat{V}^*$**
- **Explanation:** Replaying a fixed finite dataset indefinitely samples transitions from the empirical distribution $(\hat{T}, \hat{R})$ rather than the true MDP $(T, R)$, so Q-learning converges to the optimal values of the empirical MDP, $\hat{V}^*$.

---

## 2. Policy Evaluation

### 2.1 Comparing $Q^\pi$ and $Q^*$
- **Answer:** **1) $Q^\pi(s, a) \le Q^*(s, a)$ for all $s, a$**
- **Explanation:** After taking action $a$ in state $s$, acting optimally from $s'$ onward achieves at least as much expected discounted return as following any fixed policy $\pi$, so $V^\pi(s') \le V^*(s')$ for all $s'$, which implies $Q^\pi(s, a) \le Q^*(s, a)$.

### 2.2 Sample-Based Estimation of $Q^\pi$

#### 2.2.1 TD Update Equation for $Q^\pi$ (SARSA)
$$Q(s_t, a_t) \leftarrow (1 - \alpha) Q(s_t, a_t) + \alpha \Big[ r_t + \gamma Q(s_{t+1}, a_{t+1}) \Big]$$
(Equivalently $r_t + \gamma Q(s_{t+1}, \pi(s_{t+1}))$ since $a_{t+1} = \pi(s_{t+1})$.)
- **Explanation:** Since we want to evaluate the fixed policy $\pi$ rather than the greedy policy, we bootstrap using the next action chosen by $\pi$ ($a_{t+1}$) instead of $\max_{a'}$.

#### 2.2.2 Linear Function Approximation Weight Update
- **Answer:** **4) $w_i \leftarrow w_i - \alpha [Q(s_t, a_t) - Q_{\text{samp}}] f_i(s_t, a_t)$**
- **Explanation:** Minimizing the squared TD error $L(w) = \frac{1}{2}(Q(s_t, a_t) - Q_{\text{samp}})^2$ via gradient descent gives $\frac{\partial L}{\partial w_i} = [Q(s_t, a_t) - Q_{\text{samp}}] f_i(s_t, a_t)$, so subtracting $\alpha \frac{\partial L}{\partial w_i}$ yields option 4.

#### 2.2.3 Classification
- **Answer:** **2) model-free**
- **Explanation:** Both algorithms update $Q$-values (or weights) directly from observed transition samples without ever estimating $T(s, a, s')$ or $R(s, a, s')$.
