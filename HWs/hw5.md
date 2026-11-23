---
layout: page
---

# STAT 201A Homework 5

Show all work and justify every step from definitions, axioms, or results proved in class. You may discuss the problems with classmates, but the solutions you submit must be written by you. Pdf files of typed or hand-written-and-scan answers are both acceptable.

This homework covers C&B §§3.3–3.5 ([Week 8 notes]({{ site.baseurl }}/Notes/8.Week8.html)) and §3.6 ([Week 9 notes]({{ site.baseurl }}/Notes/9.Week9.html)).

---

**1. Cauchy distribution from an angle.** A lamp sits at distance 1 from a long straight wall, at the point facing position 0 on the wall. The lamp sends a thin beam at an angle $U$ from the perpendicular, where $U \sim$ uniform$(-\frac{\pi}{2}, \frac{\pi}{2})$, and the beam hits the wall at position $X = \tan U$.

- **(a)** Show that $X$ has the Cauchy(0, 1) pdf $f(x) = \dfrac{1}{\pi (1 + x^2)}$, $-\infty < x < \infty$.
- **(b)** Show that $1/X$ also has the Cauchy(0, 1) distribution.
- **(c)** For constants $\mu$ and $\sigma > 0$, find the pdf of $Y = \mu + \sigma X$, and explain why the Cauchy family is a location–scale family. Why can $\mu$ and $\sigma^2$ not be the mean and variance of $Y$?

**2. (C&B Exercises 3.28 and 3.29)** Show that each of the following families is an exponential family, and describe its natural parameter space.

- **(a)** The beta($\alpha$, $\beta$) family, (i) with $\alpha$ known, and (ii) with both $\alpha$ and $\beta$ unknown.
- **(b)** The negative binomial($r$, $p$) family with $r$ known, $0 < p < 1$.

**3. (C&B Exercise 3.32)**

- **(a)** If an exponential family can be written in the natural form (3.4.7), $f(x \mid \boldsymbol{\eta}) = h(x) c^{\ast}(\boldsymbol{\eta}) \exp\left( \sum_{i=1}^k \eta_i t_i(x) \right)$, show that the identities of Theorem 3.4.2 simplify to

  $$
  \mathrm{E}\, t_j(X) = -\frac{\partial}{\partial \eta_j} \log c^{\ast}(\boldsymbol{\eta}), \qquad \mathrm{Var}\, t_j(X) = -\frac{\partial^2}{\partial \eta_j^2} \log c^{\ast}(\boldsymbol{\eta}).
  $$

- **(b)** Use these identities to calculate the mean and variance of a gamma($\alpha$, $\beta$) random variable with $\alpha$ known.

**4. (C&B Exercise 3.33(b, c))** For each of the following families, (i) verify that it is an exponential family, and (ii) describe the curve on which the parameter vector $\theta$ lies. Is the family full or curved (Definition 3.4.7)?

- **(a)** n($\theta$, $a\theta^2$), $\theta \ne 0$, with $a > 0$ known.
- **(b)** gamma($\alpha$, $1/\alpha$), $\alpha > 0$. What is $\mathrm{E}X$ for every member of this family?

**5. (C&B Exercise 3.24(e))** Let $X \sim$ exponential(1), and for constants $-\infty < \alpha < \infty$ and $\gamma > 0$ let $Y = \alpha - \gamma \log X$. Then $Y$ has the *Gumbel*($\alpha$, $\gamma$) distribution, also called the extreme value distribution.

- **(a)** Derive the pdf of $Y$ and verify that it is a pdf.
- **(b)** Show that the Gumbel family is a location–scale family, and identify the standard pdf $f(z)$ of the family.
- **(c)** You may use, without proof, that $W = -\log X$ has $\mathrm{E}W = .5772\ldots$ (Euler's constant) and $\mathrm{Var}\, W = \pi^2/6$. Use Theorem 3.5.7 to find $\mathrm{E}Y$ and $\mathrm{Var}\, Y$.

**6. Chernoff bounds (C&B Exercise 3.45(b)).** Let $X$ have mgf $M_X(t)$ for $-h < t < h$.

- **(a)** Prove that $P(X \le a) \le e^{-at} M_X(t)$ for $-h < t < 0$. *(A proof like the one for Chebychev's Inequality works. The companion bound $P(X \ge a) \le e^{-at} M_X(t)$ for $0 < t < h$ is proved in the same way; you may use it below.)*
- **(b)** Let $Z \sim$ n(0, 1). Minimize the upper-tail bound over $t > 0$ to show that $P(Z \ge a) \le e^{-a^2/2}$ for $a > 0$.
- **(c)** Compare three upper bounds for $P(Z \ge a)$: the bound in (b); the bound $\frac{1}{2a^2}$ from Chebychev's Inequality and the symmetry of $Z$; and the bound $\frac{1}{\sqrt{2\pi}} \frac{e^{-a^2/2}}{a}$ from Example 3.6.3. Tabulate them with the exact value for $a = 1, 2, 3$. Which bound is the best, and for which $a$ does the bound in (b) beat Chebychev?

**7. A Stein-type identity for the beta (C&B Exercise 3.49(b)).** Let $X \sim$ beta($\alpha$, $\beta$) with $\alpha > 1$ and let $g$ be a differentiable function on $(0, 1)$ that is bounded with a bounded derivative.

- **(a)** Prove that

  $$
  \mathrm{E}\left[ g(X) \left( \beta - (\alpha - 1) \frac{1 - X}{X} \right) \right] = \mathrm{E}\big[ (1 - X) g'(X) \big].
  $$

  *Hint:* integrate by parts, as in the proof of Stein's Lemma, and check that the boundary terms vanish.
- **(b)** Use (a) with $g(x) = x$ to find $\mathrm{E}X$, and with $g(x) = 1$ to find $\mathrm{E}(1/X)$.
- **(c)** Check your answer for $\mathrm{E}(1/X)$ by recognizing a beta kernel.
