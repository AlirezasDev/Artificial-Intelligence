# Written Homework 7 — Particle Filtering and Naive Bayes (HW7)

Artificial Intelligence — Iran University of Science and Technology (Fall 2020)

---

## 1. Particle Filtering: Where are the Two Cars?

Transition model: $P(X_t^{(i)} \mid X_{t-1}^{(i)}) = D(X_t^{(i)} - X_{t-1}^{(i)})$ independently for $i \in \{1, 2\}$.
GPS observation model: $P(G_t^{(i)} \mid X_t^{(i)}) = E_G(X_t^{(i)} - G_t^{(i)})$.

### 1.1 Single Particle Dynamics

Initial particle at $t = 3$: $(X_3^{(1)} = -1, X_3^{(2)} = 2)$.

#### 1.1.1 Transition to $(X_4^{(1)} = -3, X_4^{(2)} = 3)$
- Car 1 drift: $d_1 = -3 - (-1) = -2 \implies D(-2) = 0.25$
- Car 2 drift: $d_2 = 3 - 2 = 1 \implies D(1) = 0.10$

$$P\big(X_4^{(1)} = -3, X_4^{(2)} = 3 \mid X_3^{(1)} = -1, X_3^{(2)} = 2\big) = 0.25 \times 0.10 = \mathbf{0.025}$$

#### 1.1.2 Joint Probability of Reaching $(-3, 3)$ at $t=4$ and $(-4, 4)$ at $t=5$ (No Sensor Readings at $t=4$)
From $t = 4$ to $t = 5$:
- Car 1 drift: $d_1 = -4 - (-3) = -1 \implies D(-1) = 0.10$
- Car 2 drift: $d_2 = 4 - 3 = 1 \implies D(1) = 0.10$

$$P = (0.25 \times 0.10) \times (0.10 \times 0.10) = 0.025 \times 0.01 = \mathbf{0.00025}$$

---

### 1.2 Particle Weighting with GPS-Only Observations

Observed at $t = 7$: $G_7^{(1)} = 2$, $G_7^{(2)} = 2$ (no cell-tower observations).

| Particle | Weight Calculation | Weight |
| :--- | :--- | :---: |
| $(X_7^{(1)} = 2, X_7^{(2)} = 2)$ | $E_G(2 - 2) \cdot E_G(2 - 2) = E_G(0) \cdot E_G(0) = 0.50 \times 0.50$ | **0.25** |
| $(X_7^{(1)} = 4, X_7^{(2)} = 1)$ | $E_G(4 - 2) \cdot E_G(1 - 2) = E_G(2) \cdot E_G(-1) = 0.07 \times 0.15$ | **0.0105** |

---

### 1.3 Marginal Beliefs at $t = 7$

Given decoupled weights: $w(2, 2) = 0.09$ and $w(4, 1) = 0.01$.
Total weight $Z = 0.09 + 0.01 = 0.10$, so normalized joint beliefs are $0.9$ on $(2, 2)$ and $0.1$ on $(4, 1)$.

| Location | $P(X_7^{(1)})$ | $P(X_7^{(2)})$ |
| :--- | :---: | :---: |
| $X_7^{(i)} = 1$ | **0** | **0.1** |
| $X_7^{(i)} = 2$ | **0.9** | **0.9** |
| $X_7^{(i)} = 4$ | **0.1** | **0** |

---

## 2. Naive Bayes

Training data ($N = 10$ points):
- $Y = 0$ (6 points): $(1,0), (1,1), (0,1), (1,0), (1,1), (1,1)$
- $Y = 1$ (4 points): $(1,1), (1,0), (1,1), (0,1)$

### 2.1 Maximum Likelihood Estimates

| $Y$ | $P(Y)$ |
| :---: | :---: |
| 0 | $6/10 = 0.6$ |
| 1 | $4/10 = 0.4$ |

| $A$ | $Y$ | $P(A \mid Y)$ |
| :---: | :---: | :---: |
| 0 | 0 | $1/6 \approx 0.1667$ |
| 1 | 0 | $5/6 \approx 0.8333$ |
| 0 | 1 | $1/4 = 0.25$ |
| 1 | 1 | $3/4 = 0.75$ |

| $B$ | $Y$ | $P(B \mid Y)$ |
| :---: | :---: | :---: |
| 0 | 0 | $2/6 = 1/3 \approx 0.3333$ |
| 1 | 0 | $4/6 = 2/3 \approx 0.6667$ |
| 0 | 1 | $1/4 = 0.25$ |
| 1 | 1 | $3/4 = 0.75$ |

### 2.2 Classification of $(A = 1, B = 1)$

Compute the unnormalized posterior $P(Y)\,P(A = 1 \mid Y)\,P(B = 1 \mid Y)$ for each class:
- For $Y = 0$:
  $$P(Y = 0, A = 1, B = 1) = \frac{6}{10} \times \frac{5}{6} \times \frac{4}{6} = \frac{1}{3} \approx 0.3333$$
- For $Y = 1$:
  $$P(Y = 1, A = 1, B = 1) = \frac{4}{10} \times \frac{3}{4} \times \frac{3}{4} = \frac{9}{40} = 0.225$$

Since $0.3333 > 0.225$, the classifier assigns label **$Y = 0$**.

### 2.3 Laplace Smoothing for $P(A \mid Y)$ with $k = 2$

With binary domain $|D_A| = 2$ and smoothing parameter $k = 2$:
$$P_{\text{Laplace}}(A = a \mid Y = y) = \frac{\text{count}(A = a, Y = y) + k}{\text{count}(Y = y) + k \cdot |D_A|} = \frac{\text{count}(A = a, Y = y) + 2}{\text{count}(Y = y) + 4}$$

| $A$ | $Y$ | $P_{\text{Laplace}}(A \mid Y)$ |
| :---: | :---: | :---: |
| 0 | 0 | $\frac{1 + 2}{6 + 4} = \frac{3}{10} = 0.3$ |
| 1 | 0 | $\frac{5 + 2}{6 + 4} = \frac{7}{10} = 0.7$ |
| 0 | 1 | $\frac{1 + 2}{4 + 4} = \frac{3}{8} = 0.375$ |
| 1 | 1 | $\frac{3 + 2}{4 + 4} = \frac{5}{8} = 0.625$ |
