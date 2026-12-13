---
layout: page
---

# STAT 201A Final Examination — Solutions

**Fall 2026 · Thursday, December 10, 2026**

**Sources.** All questions are new. The closest course material: Q1 uses Theorem 3.6.1 and its Markov and mean–variance forms; Q2 uses Example 2.3.13, (3.2.11), and (3.2.12); Q3 parallels the Week 8 check question on $\mathrm{E}(1/X)$ for the beta; Q4 uses Theorem 3.5.6; Q5 uses Theorem 3.4.2; Q6 follows Example 4.1.12.

---

**1. [16 points]** Let $X \sim$ Poisson$(\lambda)$. Bound $P(X \ge 2\lambda)$ using Markov's Inequality, and again using Chebychev's Inequality. For which values of $\lambda$ is the Chebychev bound smaller?

**Solution.** For the Poisson, $\mathrm{E}X = \mathrm{Var}\, X = \lambda$.

- **Markov:** since $X \ge 0$, Theorem 3.6.1 with $g(x) = x$ and $r = 2\lambda$ gives

  $$
  P(X \ge 2\lambda) \le \frac{\mathrm{E}X}{2\lambda} = \frac{1}{2}.
  $$

- **Chebychev:** if $X \ge 2\lambda$, then $X - \lambda \ge \lambda$, so $\lbrace X \ge 2\lambda \rbrace \subset \lbrace \lvert X - \lambda \rvert \ge \lambda \rbrace$. Theorem 3.6.1 with $g(x) = (x - \lambda)^2$ and $r = \lambda^2$ gives

  $$
  P(X \ge 2\lambda) \le P(\lvert X - \lambda \rvert \ge \lambda) \le \frac{\mathrm{Var}\, X}{\lambda^2} = \frac{1}{\lambda}.
  $$

- **Comparison:** $\frac{1}{\lambda} < \frac{1}{2}$ if and only if $\lambda > 2$. For $\lambda < 2$, Markov is smaller; at $\lambda = 2$ the bounds are equal.

For example, with $\lambda = 4$ the bounds are $.5$ and $.25$, while the exact value is $P(X \ge 8) \approx .051$.

*Grading:* 5 for Markov, 7 for Chebychev (2 for the event inclusion, 3 for Theorem 3.6.1 with the variance, 2 for $1/\lambda$), 4 for $\lambda > 2$.

---

**2. [20 points]** An inbox receives $n = 200$ emails. Each email is spam with probability $p = .01$, independently of the others. Let $X$ be the number of spam emails.

- **(a) [10]** What is the exact distribution of $X$? Name a distribution that approximates it, explain why the approximation is reasonable, and use it to approximate $P(X \le 1)$.
- **(b) [10]** Emails are read one at a time from a long stream, with the same independence and $p = .01$, until the first spam appears. Let $N$ be the number of emails read. Name the distribution of $N$ and find $\mathrm{E}N$. Show that $P(N > 150 \mid N > 100) = P(N > 50)$.

**Solution.**

**(a) [10]** $X$ counts successes in a fixed number of independent trials with the same success probability, so $X \sim$ binomial$(200, .01)$. Since $n$ is large, $p$ is small, and $np = 2$ is moderate, $X$ is approximately Poisson$(\lambda)$ with $\lambda = np = 2$ (the binomial-to-Poisson limit, Example 2.3.13). Then

$$
P(X \le 1) \approx e^{-2} + 2e^{-2} = 3e^{-2} \approx .406.
$$

For comparison, the exact value is $(.99)^{200} + 200(.01)(.99)^{199} \approx .4046$.

*Grading:* 3 for binomial$(200, .01)$, 3 for Poisson$(2)$ with a reason, 4 for $3e^{-2}$. An exact binomial computation in place of the approximation earns 2 of the last 4.

**(b) [10]** $N$ is the trial on which the first success occurs, so $N \sim$ geometric$(.01)$: $P(N = n) = .01(.99)^{n - 1}$, $n = 1, 2, \dots$, and $\mathrm{E}N = 1/p = 100$. The event $\lbrace N > n \rbrace$ means the first $n$ emails are not spam, so $P(N > n) = (.99)^n$ by (3.2.12). Since $\lbrace N > 150 \rbrace \subset \lbrace N > 100 \rbrace$,

$$
P(N > 150 \mid N > 100) = \frac{P(N > 150)}{P(N > 100)} = \frac{(.99)^{150}}{(.99)^{100}} = (.99)^{50} = P(N > 50).
$$

This is the memoryless property (3.2.11); numerically, $(.99)^{50} \approx .605$.

*Grading:* 3 for geometric$(.01)$, 2 for $\mathrm{E}N = 100$, 2 for $P(N > n) = (.99)^n$, 3 for the conditional probability.

---

**3. [17 points]** Let $X \sim$ gamma$(\alpha, \beta)$ with pdf $f(x) = \frac{1}{\Gamma(\alpha)\beta^{\alpha}} x^{\alpha - 1} e^{-x/\beta}$, $x > 0$. For $\alpha > 1$, find $\mathrm{E}(1/X)$ by recognizing a gamma kernel.

**Solution.** For $\alpha > 1$,

$$
\mathrm{E}\frac{1}{X} = \frac{1}{\Gamma(\alpha)\beta^{\alpha}} \int_0^{\infty} x^{(\alpha - 1) - 1} e^{-x/\beta}\, dx = \frac{\Gamma(\alpha - 1)\beta^{\alpha - 1}}{\Gamma(\alpha)\beta^{\alpha}} = \frac{1}{(\alpha - 1)\beta},
$$

where the integral is the gamma$(\alpha - 1, \beta)$ kernel, evaluated by (3.3.8), and the last step uses $\Gamma(\alpha) = (\alpha - 1)\Gamma(\alpha - 1)$ (3.3.3).

(Not graded: $\alpha > 1$ is needed so that $\alpha - 1$ is a valid gamma shape parameter. For $\alpha \le 1$, $\int_0^1 x^{\alpha - 2}\, dx = \infty$, so $\mathrm{E}(1/X)$ does not exist.)

*Grading:* 5 for the integral, 7 for recognizing the gamma$(\alpha - 1, \beta)$ kernel and evaluating it by (3.3.8), 5 for simplifying with (3.3.3) to $1/((\alpha - 1)\beta)$.

---

**4. [17 points]** Let $X \sim \mathrm{n}(\mu, \sigma^2)$. Find $\mathrm{E}\lvert X - \mu \rvert$ by writing $X = \sigma Z + \mu$ with $Z \sim \mathrm{n}(0, 1)$.

**Solution.** By Theorem 3.5.6, $Z = (X - \mu)/\sigma \sim \mathrm{n}(0, 1)$ and $\lvert X - \mu \rvert = \sigma \lvert Z \rvert$, so $\mathrm{E}\lvert X - \mu \rvert = \sigma\, \mathrm{E}\lvert Z \rvert$. By the symmetry of the standard normal pdf,

$$
\mathrm{E}\lvert Z \rvert = 2 \int_0^{\infty} z \frac{1}{\sqrt{2\pi}} e^{-z^2/2}\, dz = \frac{2}{\sqrt{2\pi}} \Big[ -e^{-z^2/2} \Big]_0^{\infty} = \frac{2}{\sqrt{2\pi}} = \sqrt{\frac{2}{\pi}}.
$$

Hence $\mathrm{E}\lvert X - \mu \rvert = \sigma \sqrt{2/\pi} \approx .798\sigma$.

*Grading:* 4 for reducing to $\sigma\, \mathrm{E}\lvert Z \rvert$, 4 for using symmetry, 7 for the integral, 2 for the answer.

---

**5. [20 points]** For $\theta > 0$, let $X$ have pdf

$$
f(x \mid \theta) = \frac{2x}{\theta} e^{-x^2/\theta}, \qquad x > 0,
$$

and $f(x \mid \theta) = 0$ for $x \le 0$.

- **(a) [10]** Show that $\lbrace f(x \mid \theta) : \theta > 0 \rbrace$ is an exponential family by identifying $h(x)$, $c(\theta)$, $w(\theta)$, and $t(x)$.
- **(b) [10]** Use Theorem 3.4.2 to find $\mathrm{E}X^2$.

**Solution.**

**(a) [10]** With the indicator,

$$
f(x \mid \theta) = \underbrace{2x\, I_{(0, \infty)}(x)}_{h(x)} \cdot \underbrace{\frac{1}{\theta}}_{c(\theta)} \cdot \exp\Big( \underbrace{-\frac{1}{\theta}}_{w(\theta)} \underbrace{x^2}_{t(x)} \Big).
$$

Here $h(x) \ge 0$ and $t(x)$ depend on $x$ only, $c(\theta) > 0$ and $w(\theta)$ depend on $\theta$ only, and the support $(0, \infty)$ does not depend on $\theta$. So this is an exponential family (3.4.1) with $k = 1$.

*Grading:* 8 for $h, c, w, t$ (2 each; the indicator may be written in $h$ or stated separately), 2 for noting that the support does not depend on $\theta$.

**(b) [10]** By (3.4.4), $\mathrm{E}[w'(\theta) t(X)] = -\frac{d}{d\theta} \log c(\theta)$. Here $w'(\theta) = 1/\theta^2$ and $\log c(\theta) = -\log\theta$, so $-\frac{d}{d\theta} \log c(\theta) = 1/\theta$ and

$$
\frac{1}{\theta^2} \mathrm{E}X^2 = \frac{1}{\theta}, \qquad \mathrm{E}X^2 = \theta.
$$

Alternatively, with the natural parameter $\eta = -1/\theta < 0$, $c^{\ast}(\eta) = -\eta$ and $\mathrm{E}X^2 = -\frac{d}{d\eta} \log(-\eta) = -\frac{1}{\eta} = \theta$.

*Grading:* 5 for stating (3.4.4) with these $w$ and $c$, 3 for the derivatives, 2 for $\mathrm{E}X^2 = \theta$.

(Check, not graded: $Y = X^2$ has pdf $\frac{1}{\theta} e^{-y/\theta}$, $y > 0$, by Theorem 2.1.5, so $X^2 \sim$ exponential$(\theta)$ and $\mathrm{E}X^2 = \theta$.)

---

**6. [10 points]** Let $(X, Y)$ have joint pdf

$$
f(x, y) = 6y, \qquad 0 < y < x < 1,
$$

and $f(x, y) = 0$ otherwise. Find the marginal pdfs $f_X(x)$ and $f_Y(y)$.

**Solution.** The support is the triangle below the diagonal of the unit square. For fixed $x$, $y$ runs over $(0, x)$; for fixed $y$, $x$ runs over $(y, 1)$. For $0 < x < 1$,

$$
f_X(x) = \int_0^x 6y\, dy = 3x^2,
$$

and for $0 < y < 1$,

$$
f_Y(y) = \int_y^1 6y\, dx = 6y(1 - y),
$$

with both marginals 0 elsewhere. Each integrates to 1, and $X \sim$ beta(3, 1), $Y \sim$ beta(2, 2).

*Grading:* 5 for $f_X$, 5 for $f_Y$. In each, 3 points are for the correct limits of integration and 2 for the result with its support. Constant limits $\int_0^1$ earn at most 1 of the 3.
