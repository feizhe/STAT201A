---
layout: page
title: "Final Review: Chapter 3 and §§4.1–4.2"
---

# Final Review: Chapter 3 and §§4.1–4.2

**The final (Thu. Dec. 10).** For Chapters 1–2, use the [Midterm Review]({{ site.baseurl }}/Notes/midterm_review.html). Theorem and equation numbers follow C&B.

---

# Part I. Common Families of Distributions (Chapter 3, Weeks 7–9)

## 1. Discrete families (§3.2)

| Distribution | pmf | Mean | Variance |
|---|---|---|---|
| discrete uniform$(1, N)$ | $\frac{1}{N}$, $x = 1, \dots, N$ | $\frac{N + 1}{2}$ | $\frac{(N + 1)(N - 1)}{12}$ |
| hypergeometric$(N, M, K)$ | $\binom{M}{x} \binom{N - M}{K - x} \Big/ \binom{N}{K}$, $x = 0, \dots, K$ | $\frac{KM}{N}$ | $\frac{KM}{N} \frac{(N - M)(N - K)}{N(N - 1)}$ |
| binomial$(n, p)$ | $\binom{n}{x} p^x (1 - p)^{n - x}$, $x = 0, \dots, n$ | $np$ | $np(1 - p)$ |
| Poisson$(\lambda)$ | $e^{-\lambda} \lambda^x / x!$, $x = 0, 1, \dots$ | $\lambda$ | $\lambda$ |
| negative binomial$(r, p)$, (3.2.10) | $\binom{r + y - 1}{y} p^r (1 - p)^y$, $y = 0, 1, \dots$ | $\frac{r(1 - p)}{p}$ | $\frac{r(1 - p)}{p^2}$ |
| geometric$(p)$ | $p(1 - p)^{x - 1}$, $x = 1, 2, \dots$ | $\frac{1}{p}$ | $\frac{1 - p}{p^2}$ |

- **Stories:** draws without replacement (hypergeometric); a fixed number $n$ of independent trials (binomial); counts of rare events (Poisson); failures before the $r$th success (negative binomial, (3.2.10)); the trial of the first success (geometric). Check which convention a problem uses: failures or trials.
- **Mgfs:** binomial $[pe^t + (1 - p)]^n$; Poisson $e^{\lambda(e^t - 1)}$; negative binomial $\left( \frac{p}{1 - (1 - p)e^t} \right)^r$ for $t < -\log(1 - p)$.

## 2. Continuous families (§3.3)

| Distribution | pdf | Mean | Variance |
|---|---|---|---|
| uniform $(a, b)$ | $\frac{1}{b - a}$, $a < x < b$ | $\frac{a + b}{2}$ | $\frac{(b - a)^2}{12}$ |
| gamma $(\alpha, \beta)$, (3.3.6) | $\frac{1}{\Gamma(\alpha) \beta^{\alpha}} x^{\alpha - 1} e^{-x/\beta}$, $x > 0$ | $\alpha\beta$ | $\alpha\beta^2$ |
| exponential $(\beta)$ = gamma $(1, \beta)$ | $\frac{1}{\beta} e^{-x/\beta}$, $x > 0$ | $\beta$ | $\beta^2$ |
| $\chi^2_p$ = gamma $(p/2, 2)$ | $\frac{1}{\Gamma(p/2) 2^{p/2}} x^{p/2 - 1} e^{-x/2}$, $x > 0$ | $p$ | $2p$ |
| $\mathrm{n}(\mu, \sigma^2)$, (3.3.13) | $\frac{1}{\sqrt{2\pi}\, \sigma} e^{-(x - \mu)^2/(2\sigma^2)}$ | $\mu$ | $\sigma^2$ |
| beta $(\alpha, \beta)$, (3.3.16) | $\frac{1}{B(\alpha, \beta)} x^{\alpha - 1} (1 - x)^{\beta - 1},\ 0 < x < 1$ | $\frac{\alpha}{\alpha + \beta}$ | $\frac{\alpha\beta}{(\alpha + \beta)^2 (\alpha + \beta + 1)}$ |
| Cauchy $(\theta)$, (3.3.19) | $\frac{1}{\pi} \frac{1}{1 + (x - \theta)^2}$ | does not exist | does not exist |

- **Mgfs:** gamma $(1 - \beta t)^{-\alpha}$ for $t < 1/\beta$; normal $e^{\mu t + \sigma^2 t^2/2}$. The Cauchy has no mgf: $\mathrm{E}\lvert X \rvert = \infty$ (3.3.20), and $\theta$ is the median.
- **Gamma and beta functions:** $\Gamma(\alpha + 1) = \alpha\Gamma(\alpha)$ (3.3.3), $\Gamma(n) = (n - 1)!$, $\Gamma(\frac{1}{2}) = \sqrt{\pi}$ (3.3.15), $B(\alpha, \beta) = \Gamma(\alpha)\Gamma(\beta)/\Gamma(\alpha + \beta)$ (3.3.17).
- **Kernel technique:** $\int_0^{\infty} x^{\alpha - 1} e^{-x/\beta}\, dx = \Gamma(\alpha)\beta^{\alpha}$ (3.3.8), so gamma moments come from shifting $\alpha$; for the beta, $\mathrm{E}X^n = B(\alpha + n, \beta)/B(\alpha, \beta)$ (3.3.18).
- **Normal:** standardize, $Z = (X - \mu)/\sigma \sim \mathrm{n}(0, 1)$; $\int e^{-z^2/2}\, dz = \sqrt{2\pi}$ by polar coordinates. Binomial $\approx \mathrm{n}(np, np(1 - p))$ when $\min(np, n(1 - p)) \ge 5$, with the continuity correction $\pm\frac{1}{2}$.
- *Optional:* lognormal, double exponential, Weibull.

## 3. Relationships among families

- **Special cases and sums:** 
  - binomial = sum of $n$ Bernoulli trials; 
  - geometric = negative binomial with $r = 1$ (counting trials); 
  - exponential = gamma$(1, \beta)$; 
  - $\chi^2_p$ = gamma$(p/2, 2)$; 
  - uniform(0, 1) = beta(1, 1).
- **Limits:** 
  - binomial $\to$ Poisson when $n \to \infty$ with $np = \lambda$;
  - hypergeometric $\to$ binomial when $N \to \infty$ with $M/N \to p$.
- **Gamma–Poisson** (3.3.9): for integer $\alpha$, $P(X \le x) = P(Y \ge \alpha)$, where $X \sim$ gamma $(\alpha, \beta)$ and $Y \sim$ Poisson $(x/\beta)$.
- **Memoryless** (3.2.11): $P(X > s \mid X > t) = P(X > s - t)$ for the geometric and the exponential.

## 4. Exponential families (§3.4)

**Key definitions and results.**

- **Form** (3.4.1): $f(x \mid \boldsymbol{\theta}) = h(x)\, c(\boldsymbol{\theta}) \exp\left( \sum_{i=1}^k w_i(\boldsymbol{\theta}) t_i(x) \right)$, with $h, t_i$ functions of $x$ only and $c, w_i$ functions of $\boldsymbol{\theta}$ only.
- **The support cannot depend on $\boldsymbol{\theta}$.** Write the support as an indicator and check. Uniform(0, $\theta$) is not an exponential family.
- **Theorem 3.4.2** (3.4.4)–(3.4.5):

  $$
  \mathrm{E}\left( \sum_{i=1}^k \frac{\partial w_i(\boldsymbol{\theta})}{\partial \theta_j} t_i(X) \right) = -\frac{\partial}{\partial \theta_j} \log c(\boldsymbol{\theta}),
  $$

  $$
  \mathrm{Var}\left( \sum_{i=1}^k \frac{\partial w_i(\boldsymbol{\theta})}{\partial \theta_j} t_i(X) \right) = -\frac{\partial^2}{\partial \theta_j^2} \log c(\boldsymbol{\theta}) - \mathrm{E}\left( \sum_{i=1}^k \frac{\partial^2 w_i(\boldsymbol{\theta})}{\partial \theta_j^2} t_i(X) \right).
  $$

- **Natural form** (3.4.7): $f(x \mid \boldsymbol{\eta}) = h(x)\, c^{\ast}(\boldsymbol{\eta}) \exp\left( \sum_i \eta_i t_i(x) \right)$, with natural parameter space $\mathcal{H} = \lbrace \boldsymbol{\eta} : \int h(x) \exp( \sum_i \eta_i t_i(x) )\, dx < \infty \rbrace$, which is convex. Here $\mathrm{E}\, t_j(X) = -\frac{\partial}{\partial \eta_j} \log c^{\ast}(\boldsymbol{\eta})$ and $\mathrm{Var}\, t_j(X) = -\frac{\partial^2}{\partial \eta_j^2} \log c^{\ast}(\boldsymbol{\eta})$ (Exercise 3.32, HW5).
- **Curved vs. full** (Definition 3.4.7): curved if $\dim \boldsymbol{\theta} = d < k$, full if $d = k$. Example: $\mathrm{n}(\mu, \mu^2)$ is curved (Example 3.4.8).
- **Members:** normal, gamma, beta, binomial, Poisson, negative binomial ($r$ known).

## 5. Location and scale families (§3.5)

| Family | pdf | Representation |
|---|---|---|
| location | $f(x - \mu)$ | $X = Z + \mu$ |
| scale | $\frac{1}{\sigma} f(x/\sigma)$ | $X = \sigma Z$ |
| location–scale | $\frac{1}{\sigma} f\left( \frac{x - \mu}{\sigma} \right)$ | $X = \sigma Z + \mu$ |

- **Theorem 3.5.6:** $X$ has pdf $\frac{1}{\sigma} f((x - \mu)/\sigma)$ if and only if $X = \sigma Z + \mu$ with $Z \sim f$. So $Z = (X - \mu)/\sigma$ has the standard pdf $f$.
- **Theorem 3.5.7:** $\mathrm{E}X = \sigma \mathrm{E}Z + \mu$ and $\mathrm{Var}\, X = \sigma^2 \mathrm{Var}\, Z$. Compute moments for $Z$, then transfer.
- **Examples:** normal and Cauchy (location–scale); gamma with $\alpha$ fixed and exponential (scale).

## 6. Inequalities (§3.6.1)

- **Chebychev** (Theorem 3.6.1): for $g \ge 0$ and $r > 0$, $P(g(X) \ge r) \le \mathrm{E}g(X)/r$. Proof: $g(X) \ge r\, I_{\lbrace g(X) \ge r \rbrace}$; take expectations.
- **Special cases:** Markov, $P(\lvert X \rvert \ge r) \le \mathrm{E}\lvert X \rvert / r$; mean–variance (Example 3.6.2), $P(\lvert X - \mu \rvert \ge t\sigma) \le 1/t^2$; mgf (Chernoff, HW5), $P(X \ge a) \le e^{-at} M_X(t)$ for $t > 0$.
- **Sharpness:** a three-point distribution attains Chebychev, so no better bound uses only $\mu$ and $\sigma^2$. The exact pdf gives more: the normal tail (3.6.1), $P(\lvert Z \rvert \ge t) \le \sqrt{2/\pi}\, e^{-t^2/2}/t$.

## 7. Identities (§3.6.2)

| Identity | Distribution | Statement | Trick |
|---|---|---|---|
| (3.6.2) | Poisson($\lambda$) | $P(X = x + 1) = \frac{\lambda}{x + 1} P(X = x)$ | ratio of pmfs |
| Stein (Lemma 3.6.5) | $\mathrm{n}(\theta, \sigma^2)$ | $\mathrm{E}[g(X)(X - \theta)] = \sigma^2 \mathrm{E}g'(X)$ | integration by parts |
| (3.6.4) | $\chi^2_p$ | $\mathrm{E}h(X) = p\, \mathrm{E}[h(Y)/Y]$, $Y \sim \chi^2_{p+2}$ | kernel of $\chi^2_{p+2}$ |
| Hwang (3.6.5) | Poisson($\lambda$) | $\mathrm{E}[\lambda g(X)] = \mathrm{E}[X g(X - 1)]$ | shift of summation index |

- Stein's Lemma requires $\mathrm{E}\lvert g'(X) \rvert < \infty$. With $g(x) = x^n$ it gives the recursion $\mathrm{E}X^{n+1} = \theta \mathrm{E}X^n + n\sigma^2 \mathrm{E}X^{n-1}$.
- The same integration by parts gives the beta identity of HW5, Problem 7.

---

# Part II. Multiple Random Variables 

## 8. Joint and marginal distributions (§4.1)

| | Discrete | Continuous |
|---|---|---|
| Joint | pmf $f(x, y) = P(X = x, Y = y)$ (Definition 4.1.3) | pdf $f(x, y)$ (Definition 4.1.10), a density |
| $P((X, Y) \in A)$ | $\sum_{(x, y) \in A} f(x, y)$ | $\iint_A f(x, y)\, dx\, dy$ |
| $\mathrm{E}g(X, Y)$ | $\sum g(x, y) f(x, y)$ | $\iint g(x, y) f(x, y)\, dx\, dy$ |
| Marginal of $X$ | $f_X(x) = \sum_y f(x, y)$ (Theorem 4.1.6) | $f_X(x) = \int f(x, y)\, dy$ |

- The joint distribution determines the marginals; the marginals do not determine the joint (Example 4.1.9).
- Draw the support before writing limits. If the support is not a rectangle, the inner limits depend on the outer variable (Example 4.1.12: $f(x, y) = e^{-y}$ on $0 < x < y < \infty$).
- Joint cdf $F(x, y) = P(X \le x, Y \le y)$, with $\partial^2 F / \partial x\, \partial y = f$ at continuity points (4.1.4).

## 9. Conditional distributions (§4.2)

- **Conditional pmf or pdf** (Definitions 4.2.1, 4.2.3): $f(y \mid x) = f(x, y)/f_X(x)$ for $f_X(x) > 0$. Geometrically: take the slice of $f$ at $x$ and rescale it to total 1.
- Conversely, $f(x, y) = f(y \mid x) f_X(x)$ builds a joint distribution from a marginal and a conditional.
- **Conditional expectation:** $\mathrm{E}(g(Y) \mid x) = \int g(y) f(y \mid x)\, dy$, and $\mathrm{Var}(Y \mid x) = \mathrm{E}(Y^2 \mid x) - [\mathrm{E}(Y \mid x)]^2$. As a function of $X$, $\mathrm{E}(Y \mid X)$ is a random variable.
- **Example 4.2.4:** $f(x, y) = e^{-y}$, $0 < x < y$. Then $X \sim$ exponential(1), $f(y \mid x) = e^{-(y - x)}$ for $y > x$, $\mathrm{E}(Y \mid X) = 1 + X$, and $\mathrm{Var}(Y \mid x) = 1 < 2 = \mathrm{Var}\, Y$.

---

# Part III. Ways of Thinking

**1. Recognize patterns.** Know each family by its story, and spot a kernel inside a sum or integral: $\int \text{kernel} = 1/\text{constant}$. Match an mgf to a known one.

**2. Reduce to a standard case.** $X = \sigma Z + \mu$: work with $Z$, then transfer (Theorems 3.5.6–3.5.7).

**3. Sort the pieces, and know where they live.** For an exponential family, separate what depends on $x$ only, on $\boldsymbol{\theta}$ only, and what links the two; the support must not depend on $\boldsymbol{\theta}$. For independence, factor into $g(x) h(y)$ on a cross-product support. The support of $f(y \mid x)$ can depend on $x$.

**4. Bound it or trade it.** When an exact answer is out of reach, throw part of it away (Chebychev), or integrate by parts to swap one expectation for an easier one (Stein, Hwang).

**5. Draw the region.** Marginal: integrate out. Conditional: slice, then rescale. Independent: every slice has the same shape.

---

# Part IV. Before You Hand In

**A short checklist.**

- Did I state the support of every pmf or pdf, joint, marginal, and conditional?
- Does each conditional pdf integrate to 1 in $y$ for every $x$?
- Which parametrization am I using? The exponential($\beta$) has mean $\beta$; the negative binomial (3.2.10) counts failures.
- For a double integral, did I draw the region and let the inner limits depend on the outer variable?
- Does the expectation exist? Is the mgf finite near 0?

**Common mistakes.**


- Treating $\mathrm{E}(Y \mid X)$ as a number, or forgetting that the support of $f(y \mid x)$ can depend on $x$.
- Using $\mathrm{E}g(X)h(Y) = \mathrm{E}g(X)\, \mathrm{E}h(Y)$ without independence, or concluding independence from $\mathrm{E}XY = \mathrm{E}X\, \mathrm{E}Y$.
- Calling a family with $\theta$-dependent support an exponential family.

**How to study.** Rework Homeworks 4–5 and the "Check your understanding" questions in the Week 7–10 notes without the solutions. §§4.1–4.2 have no homework, so work the Week 10 practice problems: C&B 4.1, 4.4(a–c), 4.5. For more practice, use the C&B exercises listed at the end of each week's notes.
