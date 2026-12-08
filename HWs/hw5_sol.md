---
layout: page
---

# STAT 201A Homework 5 Solutions

Numbers such as (3.4.7) and Theorem 3.5.7 refer to Casella & Berger (C&B). The tools used most often are

- **Transformations (Theorems 2.1.5 and 2.1.8).** If $Y = g(X)$ with $g$ monotone on each piece of a partition of the support, $f_Y(y) = \sum_i f_X(g_i^{-1}(y)) \left\lvert \frac{d}{dy} g_i^{-1}(y) \right\rvert$.
- **Exponential families (3.4.1).** $f(x \mid \boldsymbol{\theta}) = h(x) c(\boldsymbol{\theta}) \exp\big( \sum_{i=1}^k w_i(\boldsymbol{\theta}) t_i(x) \big)$, with $h(x) \ge 0$ and $c(\boldsymbol{\theta}) \ge 0$; the natural parameter space is $\mathcal{H} = \lbrace \boldsymbol{\eta} : \int h(x) \exp( \sum \eta_i t_i(x) )\, dx < \infty \rbrace$.
- **Location–scale (Theorems 3.5.6 and 3.5.7).** $X$ has pdf $\frac{1}{\sigma} f\big( \frac{x - \mu}{\sigma} \big)$ if and only if $X = \sigma Z + \mu$ with $Z \sim f$, and then $\mathrm{E}X = \sigma \mathrm{E}Z + \mu$, $\mathrm{Var}\, X = \sigma^2 \mathrm{Var}\, Z$.
- **Kernels.** $\int_0^{\infty} x^{\alpha - 1} e^{-x/\beta}\, dx = \Gamma(\alpha) \beta^{\alpha}$ and $\int_0^1 x^{\alpha - 1} (1 - x)^{\beta - 1}\, dx = B(\alpha, \beta) = \frac{\Gamma(\alpha) \Gamma(\beta)}{\Gamma(\alpha + \beta)}$.

The numerical answers were checked in Python (scipy): the table in Problem 6, the crossing points in 6(c), the Gumbel mean and variance by numerical integration, and the beta identity of Problem 7 for $\alpha = 3.5$, $\beta = 2.2$, $g = \sin$.

---

**1. Cauchy distribution from an angle.** A lamp sits at distance 1 from a long straight wall, at the point facing position 0 on the wall. The lamp sends a thin beam at an angle $U$ from the perpendicular, where $U \sim$ uniform$(-\frac{\pi}{2}, \frac{\pi}{2})$, and the beam hits the wall at position $X = \tan U$.

- **(a)** Show that $X$ has the Cauchy(0, 1) pdf $f(x) = \dfrac{1}{\pi (1 + x^2)}$, $-\infty < x < \infty$.
- **(b)** Show that $1/X$ also has the Cauchy(0, 1) distribution.
- **(c)** For constants $\mu$ and $\sigma > 0$, find the pdf of $Y = \mu + \sigma X$, and explain why the Cauchy family is a location–scale family. Why can $\mu$ and $\sigma^2$ not be the mean and variance of $Y$?

**Solution.**

**(a)** $U$ has pdf $f_U(u) = \frac{1}{\pi}$ on $(-\frac{\pi}{2}, \frac{\pi}{2})$. On this interval $g(u) = \tan u$ is increasing and maps onto $(-\infty, \infty)$, with inverse $g^{-1}(x) = \arctan x$ and $\frac{d}{dx} \arctan x = \frac{1}{1 + x^2}$. By Theorem 2.1.5,

$$
f_X(x) = f_U(\arctan x) \left\lvert \frac{d}{dx} \arctan x \right\rvert = \frac{1}{\pi} \cdot \frac{1}{1 + x^2}, \qquad -\infty < x < \infty .
$$

**(b)** $P(X = 0) = 0$, so $Y = 1/X$ is defined with probability 1. Use Theorem 2.1.8 with $A_0 = \lbrace 0 \rbrace$, $A_1 = (-\infty, 0)$, $A_2 = (0, \infty)$. On each of $A_1$ and $A_2$, $g(x) = 1/x$ is decreasing, with inverse $x = 1/y$ and $\left\lvert \frac{dx}{dy} \right\rvert = \frac{1}{y^2}$. $A_1$ is mapped onto $(-\infty, 0)$ and $A_2$ onto $(0, \infty)$, so each $y \ne 0$ receives exactly one term:

$$
f_Y(y) = f_X\!\left( \frac{1}{y} \right) \frac{1}{y^2} = \frac{1}{\pi \left( 1 + 1/y^2 \right) y^2} = \frac{1}{\pi (y^2 + 1)}, \qquad y \ne 0 .
$$

This is the Cauchy(0, 1) pdf (the single point $y = 0$ has probability 0).

*Geometric version.* For $U \in (0, \frac{\pi}{2})$, $1/\tan U = \tan(\frac{\pi}{2} - U)$, and for $U \in (-\frac{\pi}{2}, 0)$, $1/\tan U = \tan(-\frac{\pi}{2} - U)$. The angle $V$ defined by $V = \frac{\pi}{2} - U$ when $U > 0$ and $V = -\frac{\pi}{2} - U$ when $U < 0$ is again uniform$(-\frac{\pi}{2}, \frac{\pi}{2})$, and $1/X = \tan V$, so (a) applies.

**(c)** By Theorem 2.1.5 (or Theorem 3.5.6), $Y = \sigma X + \mu$ has pdf

$$
f_Y(y) = \frac{1}{\sigma} f\!\left( \frac{y - \mu}{\sigma} \right) = \frac{1}{\pi \sigma} \cdot \frac{1}{1 + \left( \frac{y - \mu}{\sigma} \right)^2}, \qquad -\infty < y < \infty .
$$

This is the Cauchy pdf (3.3.19) with location $\mu$ and scale $\sigma$ (Exercise 3.39). Every member of the family has the form $\frac{1}{\sigma} f\big( \frac{y - \mu}{\sigma} \big)$ with the single standard pdf $f(z) = \frac{1}{\pi(1 + z^2)}$, so by Definition 3.5.5 the Cauchy family is a location–scale family with location $\mu$ and scale $\sigma$.

$\mu$ and $\sigma^2$ cannot be the mean and variance because $Y$ has neither: $\mathrm{E}\lvert X \rvert = \frac{2}{\pi} \int_0^{\infty} \frac{x}{1 + x^2}\, dx = \frac{1}{\pi} \log(1 + x^2) \Big\rvert_0^{\infty} = \infty$ (3.3.20), so $\mathrm{E}X$ does not exist, and neither does $\mathrm{E}Y = \sigma \mathrm{E}X + \mu$ or $\mathrm{Var}\, Y$. Instead, $\mu$ is the median and center of symmetry, and since $P(X \le 1) = \frac{1}{2} + \frac{1}{\pi} \arctan 1 = \frac{3}{4}$, the quartiles of $Y$ are $\mu \pm \sigma$: $\sigma$ is half the interquartile range.

---

**2. (C&B Exercises 3.28 and 3.29)** Show that each of the following families is an exponential family, and describe its natural parameter space.

- **(a)** The beta($\alpha$, $\beta$) family, (i) with $\alpha$ known, and (ii) with both $\alpha$ and $\beta$ unknown.
- **(b)** The negative binomial($r$, $p$) family with $r$ known, $0 < p < 1$.

**Solution.**

**(a)** The beta pdf is $f(x \mid \alpha, \beta) = \frac{1}{B(\alpha, \beta)} x^{\alpha - 1} (1 - x)^{\beta - 1}$, $0 < x < 1$, with $\alpha > 0$, $\beta > 0$.

*(i)* $\alpha$ known, parameter $\beta$. Write $(1 - x)^{\beta - 1} = (1 - x)^{-1} \exp\big( \beta \log(1 - x) \big)$:

$$
h(x) = \frac{x^{\alpha - 1}}{1 - x} I_{(0, 1)}(x), \qquad c(\beta) = \frac{1}{B(\alpha, \beta)}, \qquad w_1(\beta) = \beta, \qquad t_1(x) = \log(1 - x),
$$

so the family has the form (3.4.1) with $k = 1$. With $\eta = \beta$, the natural parameter space is the set of $\eta$ with

$$
\int_0^1 h(x) e^{\eta \log(1 - x)}\, dx = \int_0^1 x^{\alpha - 1} (1 - x)^{\eta - 1}\, dx < \infty .
$$

Near $x = 0$ the integrand behaves like $x^{\alpha - 1}$, which is integrable because $\alpha > 0$. Near $x = 1$ it behaves like $(1 - x)^{\eta - 1}$, which is integrable if and only if $\eta > 0$. So $\mathcal{H} = \lbrace \eta : \eta > 0 \rbrace = (0, \infty)$, the original range of $\beta$. (Using $w_1 = \beta - 1$ and $h(x) = x^{\alpha - 1} I_{(0,1)}(x)$ instead gives $\mathcal{H} = (-1, \infty)$; the two descriptions differ by the shift.)

*(ii)* Both unknown. Write $x^{\alpha - 1} (1 - x)^{\beta - 1} = \frac{1}{x(1 - x)} \exp\big( \alpha \log x + \beta \log(1 - x) \big)$:

$$
h(x) = \frac{1}{x(1 - x)} I_{(0, 1)}(x), \quad c(\alpha, \beta) = \frac{1}{B(\alpha, \beta)}, \quad w_1 = \alpha,\ t_1(x) = \log x, \quad w_2 = \beta,\ t_2(x) = \log(1 - x),
$$

so the family has the form (3.4.1) with $k = 2$. The natural parameter space is the set of $(\eta_1, \eta_2)$ with $\int_0^1 x^{\eta_1 - 1} (1 - x)^{\eta_2 - 1}\, dx < \infty$. By the same endpoint argument, this holds if and only if $\eta_1 > 0$ and $\eta_2 > 0$, so $\mathcal{H} = (0, \infty) \times (0, \infty)$. The family is full ($d = k = 2$).

**(b)** The negative binomial pmf (3.2.10), counting failures before the $r$th success, is

$$
f(x \mid p) = \binom{r + x - 1}{x} p^r (1 - p)^x = \binom{r + x - 1}{x} p^r \exp\big( x \log(1 - p) \big), \qquad x = 0, 1, 2, \dots
$$

So, with $r$ known,

$$
h(x) = \binom{r + x - 1}{x} I_{\lbrace 0, 1, 2, \dots \rbrace}(x), \qquad c(p) = p^r, \qquad w_1(p) = \log(1 - p), \qquad t_1(x) = x .
$$

The natural parameter is $\eta = \log(1 - p)$, and the natural parameter space is the set of $\eta$ with

$$
\sum_{x=0}^{\infty} \binom{r + x - 1}{x} e^{\eta x} < \infty .
$$

With $q = e^{\eta}$, the negative binomial series gives $\sum_{x=0}^{\infty} \binom{r + x - 1}{x} q^x = (1 - q)^{-r}$ for $0 < q < 1$. For $q \ge 1$ every term is at least 1, so the series diverges. Hence $\mathcal{H} = \lbrace \eta : e^{\eta} < 1 \rbrace = (-\infty, 0)$. This is exactly the set of values of $\log(1 - p)$ for $0 < p < 1$.

---

**3. (C&B Exercise 3.32)**

- **(a)** If an exponential family can be written in the natural form (3.4.7), $f(x \mid \boldsymbol{\eta}) = h(x) c^{\ast}(\boldsymbol{\eta}) \exp\left( \sum_{i=1}^k \eta_i t_i(x) \right)$, show that the identities of Theorem 3.4.2 simplify to

  $$
  \mathrm{E}\, t_j(X) = -\frac{\partial}{\partial \eta_j} \log c^{\ast}(\boldsymbol{\eta}), \qquad \mathrm{Var}\, t_j(X) = -\frac{\partial^2}{\partial \eta_j^2} \log c^{\ast}(\boldsymbol{\eta}).
  $$

- **(b)** Use these identities to calculate the mean and variance of a gamma($\alpha$, $\beta$) random variable with $\alpha$ known.

**Solution.**

**(a)** The natural form is (3.4.1) with parameter $\boldsymbol{\theta} = \boldsymbol{\eta}$, $c = c^{\ast}$, and $w_i(\boldsymbol{\eta}) = \eta_i$. Then

$$
\frac{\partial w_i(\boldsymbol{\eta})}{\partial \eta_j} = \begin{cases} 1, & i = j, \\ 0, & i \ne j, \end{cases} \qquad \frac{\partial^2 w_i(\boldsymbol{\eta})}{\partial \eta_j^2} = 0 \text{ for all } i .
$$

So $\sum_{i=1}^k \frac{\partial w_i}{\partial \eta_j} t_i(X) = t_j(X)$, and the expectation term on the right of (3.4.5) is $\mathrm{E}(0) = 0$. Substituting in (3.4.4) and (3.4.5) gives

$$
\mathrm{E}\, t_j(X) = -\frac{\partial}{\partial \eta_j} \log c^{\ast}(\boldsymbol{\eta}), \qquad \mathrm{Var}\, t_j(X) = -\frac{\partial^2}{\partial \eta_j^2} \log c^{\ast}(\boldsymbol{\eta}).
$$

**(b)** With $\alpha$ known,

$$
f(x \mid \beta) = \frac{1}{\Gamma(\alpha) \beta^{\alpha}} x^{\alpha - 1} e^{-x/\beta} = \underbrace{\frac{x^{\alpha - 1}}{\Gamma(\alpha)} I_{(0, \infty)}(x)}_{h(x)} \cdot \beta^{-\alpha} \cdot \exp\left( -\frac{1}{\beta} x \right).
$$

The natural parameter is $\eta = -1/\beta < 0$ with $t(x) = x$, and $\beta^{-\alpha} = (-\eta)^{\alpha}$, so $c^{\ast}(\eta) = (-\eta)^{\alpha}$ and $\log c^{\ast}(\eta) = \alpha \log(-\eta)$. By (a),

$$
\mathrm{E}X = -\frac{d}{d\eta} \alpha \log(-\eta) = -\frac{\alpha}{\eta} = \alpha \beta, \qquad \mathrm{Var}\, X = -\frac{d^2}{d\eta^2} \alpha \log(-\eta) = \frac{\alpha}{\eta^2} = \alpha \beta^2,
$$

in agreement with the direct computation in §3.3.

---

**4. (C&B Exercise 3.33(b, c))** For each of the following families, (i) verify that it is an exponential family, and (ii) describe the curve on which the parameter vector $\theta$ lies. Is the family full or curved (Definition 3.4.7)?

- **(a)** n($\theta$, $a\theta^2$), $\theta \ne 0$, with $a > 0$ known.
- **(b)** gamma($\alpha$, $1/\alpha$), $\alpha > 0$. What is $\mathrm{E}X$ for every member of this family?

**Solution.**

**(a)** (i) Expand the exponent: $\frac{(x - \theta)^2}{2a\theta^2} = \frac{x^2}{2a\theta^2} - \frac{x}{a\theta} + \frac{1}{2a}$. So

$$
f(x \mid \theta) = \frac{1}{\sqrt{2\pi a}\, \lvert \theta \rvert} e^{-1/(2a)} \exp\left( -\frac{1}{2a\theta^2} x^2 + \frac{1}{a\theta} x \right),
$$

which is (3.4.1) with $k = 2$ and

$$
h(x) = 1, \quad c(\theta) = \frac{e^{-1/(2a)}}{\sqrt{2\pi a}\, \lvert \theta \rvert}, \quad w_1(\theta) = -\frac{1}{2a\theta^2},\ t_1(x) = x^2, \quad w_2(\theta) = \frac{1}{a\theta},\ t_2(x) = x .
$$

*(ii)* In the $(\mu, \sigma^2)$ plane of the normal family, the parameter is $(\mu, \sigma^2) = (\theta, a\theta^2)$, which traces the parabola $\sigma^2 = a\mu^2$ with the vertex $(0, 0)$ removed. In natural coordinates, $(w_1, w_2) = \big( -\frac{1}{2a\theta^2}, \frac{1}{a\theta} \big)$ satisfies $w_1 = -\frac{a}{2} w_2^2$, again a parabola with the vertex removed ($w_2 \ne 0$). The parameter $\theta$ has dimension $d = 1 < k = 2$, so the family is **curved**. The parabola does not lie on a line, so the two statistics $x^2$ and $x$ cannot be combined into one, and the curvature is genuine. (Compare Example 3.4.8, the case $a = 1$.)

**(b)** (i) The gamma($\alpha$, $1/\alpha$) pdf is

$$
f(x \mid \alpha) = \frac{1}{\Gamma(\alpha) (1/\alpha)^{\alpha}} x^{\alpha - 1} e^{-\alpha x} = \frac{\alpha^{\alpha}}{\Gamma(\alpha)} \cdot \frac{1}{x} I_{(0, \infty)}(x) \cdot \exp\big( \alpha \log x - \alpha x \big), \qquad x > 0,
$$

which is (3.4.1) with $k = 2$ and

$$
h(x) = \frac{1}{x} I_{(0, \infty)}(x), \quad c(\alpha) = \frac{\alpha^{\alpha}}{\Gamma(\alpha)}, \quad w_1(\alpha) = \alpha,\ t_1(x) = \log x, \quad w_2(\alpha) = -\alpha,\ t_2(x) = x .
$$

*(ii)* In the $(\alpha, \beta)$ plane of the gamma family, the parameter lies on the hyperbola $\alpha\beta = 1$, $\alpha > 0$. In natural coordinates, $(w_1, w_2) = (\alpha, -\alpha)$ lies on the open ray $w_2 = -w_1$, $w_1 > 0$.

*Full or curved?* In the representation above, $d = 1 < k = 2$, so by Definition 3.4.7 the family is curved. But the curve is (part of) a line, so the two terms combine: $\alpha \log x - \alpha x = \alpha (\log x - x)$, and

$$
f(x \mid \alpha) = \frac{1}{x} I_{(0, \infty)}(x) \cdot \frac{\alpha^{\alpha}}{\Gamma(\alpha)} \cdot \exp\big( \alpha\, t(x) \big), \qquad t(x) = \log x - x .
$$

This is a one-parameter exponential family with $k = 1 = d$, so it is a **full** exponential family. Its natural parameter space is $\lbrace \eta : \int_0^{\infty} x^{\eta - 1} e^{-\eta x}\, dx < \infty \rbrace = (0, \infty)$, exactly the range of $\alpha$. Either answer earns credit if the representation is stated; the point is that (b), unlike (a), is curved only in appearance.

*Mean.* $\mathrm{E}X = \alpha \beta = \alpha \cdot \frac{1}{\alpha} = 1$ for every member of the family. (Also $\mathrm{Var}\, X = \alpha \beta^2 = 1/\alpha$, so this is the family of gamma distributions with mean 1, indexed by the precision $\alpha$.)

---

**5. (C&B Exercise 3.24(e))** Let $X \sim$ exponential(1), and for constants $-\infty < \alpha < \infty$ and $\gamma > 0$ let $Y = \alpha - \gamma \log X$. Then $Y$ has the *Gumbel*($\alpha$, $\gamma$) distribution, also called the extreme value distribution.

- **(a)** Derive the pdf of $Y$ and verify that it is a pdf.
- **(b)** Show that the Gumbel family is a location–scale family, and identify the standard pdf $f(z)$ of the family.
- **(c)** You may use, without proof, that $W = -\log X$ has $\mathrm{E}W = .5772\ldots$ (Euler's constant) and $\mathrm{Var}\, W = \pi^2/6$. Use Theorem 3.5.7 to find $\mathrm{E}Y$ and $\mathrm{Var}\, Y$.

**Solution.**

**(a)** $g(x) = \alpha - \gamma \log x$ is decreasing on $(0, \infty)$ and maps it onto $(-\infty, \infty)$. Solving $y = \alpha - \gamma \log x$ gives $x = g^{-1}(y) = e^{-(y - \alpha)/\gamma}$, with $\frac{d}{dy} g^{-1}(y) = -\frac{1}{\gamma} e^{-(y - \alpha)/\gamma}$. With $f_X(x) = e^{-x}$, Theorem 2.1.5 gives

$$
f_Y(y) = f_X\big( g^{-1}(y) \big) \left\lvert \frac{d}{dy} g^{-1}(y) \right\rvert = \frac{1}{\gamma} e^{-(y - \alpha)/\gamma} \exp\left( -e^{-(y - \alpha)/\gamma} \right), \qquad -\infty < y < \infty .
$$

*It is a pdf.* $f_Y(y) > 0$ for all $y$. Substitute $u = e^{-(y - \alpha)/\gamma}$, so $du = -\frac{1}{\gamma} u\, dy$, and $u$ runs from $\infty$ to 0 as $y$ runs from $-\infty$ to $\infty$:

$$
\int_{-\infty}^{\infty} f_Y(y)\, dy = \int_0^{\infty} e^{-u}\, du = 1 .
$$

**(b)** Let $f(z) = e^{-z} \exp(-e^{-z}) = \exp(-z - e^{-z})$, $-\infty < z < \infty$, the pdf in (a) with $\alpha = 0$, $\gamma = 1$. Then

$$
f_Y(y) = \frac{1}{\gamma} f\!\left( \frac{y - \alpha}{\gamma} \right),
$$

so by Definition 3.5.5 the Gumbel family is a location–scale family with location $\alpha$, scale $\gamma$, and standard pdf $f(z) = \exp(-z - e^{-z})$. Equivalently, $Y = \gamma W + \alpha$ with $W = -\log X \sim f$, as in Theorem 3.5.6.

**(c)** $W = -\log X$ has pdf $f(z)$ (part (b)), with $\mathrm{E}W = .5772$ and $\mathrm{Var}\, W = \pi^2/6$. By Theorem 3.5.7 with $\mu = \alpha$ and $\sigma = \gamma$,

$$
\mathrm{E}Y = \gamma \mathrm{E}W + \alpha = \alpha + .5772\, \gamma, \qquad \mathrm{Var}\, Y = \gamma^2 \mathrm{Var}\, W = \frac{\pi^2 \gamma^2}{6} .
$$

As in the Cauchy family, the location $\alpha$ is not the mean, and $\gamma^2$ is not the variance.

---

**6. Chernoff bounds (C&B Exercise 3.45(b)).** Let $X$ have mgf $M_X(t)$ for $-h < t < h$.

- **(a)** Prove that $P(X \le a) \le e^{-at} M_X(t)$ for $-h < t < 0$. *(A proof like the one for Chebychev's Inequality works. The companion bound $P(X \ge a) \le e^{-at} M_X(t)$ for $0 < t < h$ is proved in the same way; you may use it below.)*
- **(b)** Let $Z \sim$ n(0, 1). Minimize the upper-tail bound over $t > 0$ to show that $P(Z \ge a) \le e^{-a^2/2}$ for $a > 0$.
- **(c)** Compare three upper bounds for $P(Z \ge a)$: the bound in (b); the bound $\frac{1}{2a^2}$ from Chebychev's Inequality and the symmetry of $Z$; and the bound $\frac{1}{\sqrt{2\pi}} \frac{e^{-a^2/2}}{a}$ from Example 3.6.3. Tabulate them with the exact value for $a = 1, 2, 3$. Which bound is the best, and for which $a$ does the bound in (b) beat Chebychev?

**Solution.**

**(a)** Fix $t \in (-h, 0)$. Because $t < 0$, multiplying by $t$ reverses the inequality, and $e^u$ is increasing, so

$$
\lbrace X \le a \rbrace = \lbrace tX \ge ta \rbrace = \lbrace e^{tX} \ge e^{ta} \rbrace .
$$

Apply Chebychev's Inequality (Theorem 3.6.1) with the nonnegative function $g(x) = e^{tx}$ and $r = e^{ta} > 0$:

$$
P(X \le a) = P\big( e^{tX} \ge e^{ta} \big) \le \frac{\mathrm{E}e^{tX}}{e^{ta}} = e^{-at} M_X(t).
$$

(For $0 < t < h$ the inequality is not reversed, $\lbrace X \ge a \rbrace = \lbrace e^{tX} \ge e^{ta} \rbrace$, and the same step gives the companion bound.)

**(b)** $M_Z(t) = e^{t^2/2}$ for all $t$. By the companion bound, $P(Z \ge a) \le e^{-at + t^2/2}$ for every $t > 0$, so the best bound of this form minimizes $q(t) = \frac{t^2}{2} - at$ over $t > 0$. $q'(t) = t - a = 0$ at $t = a > 0$, and $q''(t) = 1 > 0$, so the minimum is $q(a) = -\frac{a^2}{2}$, and

$$
P(Z \ge a) \le e^{-a^2/2}, \qquad a > 0 .
$$

**(c)** *The Chebychev bound.* $P(\lvert Z \rvert \ge a) \le \frac{1}{a^2}$ by Chebychev's Inequality in mean–variance form (Example 3.6.2) with $\mu = 0$, $\sigma = 1$, and $P(Z \ge a) = \frac{1}{2} P(\lvert Z \rvert \ge a)$ by symmetry, so $P(Z \ge a) \le \frac{1}{2a^2}$. Values to four decimals:

| $a$ | Chernoff $e^{-a^2/2}$ | Chebychev $\frac{1}{2a^2}$ | Example 3.6.3 $\frac{e^{-a^2/2}}{a\sqrt{2\pi}}$ | Exact $P(Z \ge a)$ |
|---|---|---|---|---|
| 1 | .6065 | .5000 | .2420 | .1587 |
| 2 | .1353 | .1250 | .0270 | .0228 |
| 3 | .0111 | .0556 | .0015 | .0013 |

- **Best bound.** The bound from Example 3.6.3 is the smallest at every $a$ in the table, and it is within 20% of the exact value at $a = 2$ and 3. It is smaller than the Chernoff bound whenever $a\sqrt{2\pi} > 1$, that is, $a > .399$, and it is always smaller than the Chebychev bound, because $a e^{-a^2/2} \le e^{-1/2} < \sqrt{2\pi}/2$. It uses the most information: the exact normal pdf.
- **Chernoff vs Chebychev.** $e^{-a^2/2} < \frac{1}{2a^2}$ if and only if $2a^2 e^{-a^2/2} < 1$. The left side increases to its maximum $4/e = 1.47$ at $a = \sqrt{2}$ and then decreases, so the inequality holds for $a < .845$ and for $a > 2.075$ (roots found numerically). For $a < .845$ both bounds exceed .7 and say little, so the useful statement is: **Chernoff beats Chebychev for $a > 2.075$**. At $a = 1$ and 2, Chebychev is smaller; at $a = 3$, Chernoff is 5 times smaller.
- **Why.** The Chernoff bound decays like $e^{-a^2/2}$, the true rate of the normal tail, while Chebychev decays only like $1/a^2$. For large $a$ the exponential always wins, but Chernoff is off by the factor $a\sqrt{2\pi}$ relative to the Example 3.6.3 bound, which matters for moderate $a$.

---

**7. A Stein-type identity for the beta (C&B Exercise 3.49(b)).** Let $X \sim$ beta($\alpha$, $\beta$) with $\alpha > 1$ and let $g$ be a differentiable function on $(0, 1)$ that is bounded with a bounded derivative.

- **(a)** Prove that

  $$
  \mathrm{E}\left[ g(X) \left( \beta - (\alpha - 1) \frac{1 - X}{X} \right) \right] = \mathrm{E}\big[ (1 - X) g'(X) \big].
  $$

  *Hint:* integrate by parts, as in the proof of Stein's Lemma, and check that the boundary terms vanish.
- **(b)** Use (a) with $g(x) = x$ to find $\mathrm{E}X$, and with $g(x) = 1$ to find $\mathrm{E}(1/X)$.
- **(c)** Check your answer for $\mathrm{E}(1/X)$ by recognizing a beta kernel.

**Solution.**

**(a)** Let $B = B(\alpha, \beta)$. Start from the right-hand side. Since $(1 - x) \cdot x^{\alpha - 1} (1 - x)^{\beta - 1} = x^{\alpha - 1} (1 - x)^{\beta}$,

$$
\mathrm{E}\big[ (1 - X) g'(X) \big] = \frac{1}{B} \int_0^1 g'(x)\, x^{\alpha - 1} (1 - x)^{\beta}\, dx .
$$

This integral is finite because $g'$ is bounded. Integrate by parts with $u = x^{\alpha - 1} (1 - x)^{\beta}$ and $dv = g'(x)\, dx$, so $v = g(x)$ and

$$
\frac{du}{dx} = (\alpha - 1) x^{\alpha - 2} (1 - x)^{\beta} - \beta x^{\alpha - 1} (1 - x)^{\beta - 1} = x^{\alpha - 1} (1 - x)^{\beta - 1} \left[ (\alpha - 1) \frac{1 - x}{x} - \beta \right].
$$

Then

$$
\mathrm{E}\big[ (1 - X) g'(X) \big] = \frac{1}{B} \Big[ g(x) x^{\alpha - 1} (1 - x)^{\beta} \Big]_0^1 + \frac{1}{B} \int_0^1 g(x) \left[ \beta - (\alpha - 1) \frac{1 - x}{x} \right] x^{\alpha - 1} (1 - x)^{\beta - 1}\, dx .
$$

*Boundary terms.* $g$ is bounded. As $x \to 1$, $(1 - x)^{\beta} \to 0$ because $\beta > 0$; as $x \to 0$, $x^{\alpha - 1} \to 0$ because $\alpha > 1$. So the bracket is 0. (This is where $\alpha > 1$ is needed. It also makes $\mathrm{E}[(1 - X)/X]$ finite, by (c), so the left-hand side of the identity exists.)

The remaining integral is $\mathrm{E}\big[ g(X) \big( \beta - (\alpha - 1) \frac{1 - X}{X} \big) \big]$, which proves the identity.

**(b)** *$g(x) = x$,* $g'(x) = 1$. The left side is $\mathrm{E}\big[ \beta X - (\alpha - 1)(1 - X) \big] = (\alpha + \beta - 1) \mathrm{E}X - (\alpha - 1)$, and the right side is $\mathrm{E}(1 - X) = 1 - \mathrm{E}X$. So

$$
(\alpha + \beta - 1) \mathrm{E}X - (\alpha - 1) = 1 - \mathrm{E}X \quad \Longrightarrow \quad (\alpha + \beta) \mathrm{E}X = \alpha \quad \Longrightarrow \quad \mathrm{E}X = \frac{\alpha}{\alpha + \beta} .
$$

*$g(x) = 1$,* $g'(x) = 0$. Then $\mathrm{E}\big[ \beta - (\alpha - 1) \frac{1 - X}{X} \big] = 0$. Since $\frac{1 - X}{X} = \frac{1}{X} - 1$,

$$
\beta = (\alpha - 1) \left( \mathrm{E}\frac{1}{X} - 1 \right) \quad \Longrightarrow \quad \mathrm{E}\frac{1}{X} = 1 + \frac{\beta}{\alpha - 1} = \frac{\alpha + \beta - 1}{\alpha - 1} .
$$

**(c)** $x^{-1} \cdot x^{\alpha - 1} (1 - x)^{\beta - 1} = x^{(\alpha - 1) - 1} (1 - x)^{\beta - 1}$ is the beta($\alpha - 1$, $\beta$) kernel, which is integrable because $\alpha - 1 > 0$. So

$$
\mathrm{E}\frac{1}{X} = \frac{B(\alpha - 1, \beta)}{B(\alpha, \beta)} = \frac{\Gamma(\alpha - 1) \Gamma(\beta)}{\Gamma(\alpha + \beta - 1)} \cdot \frac{\Gamma(\alpha + \beta)}{\Gamma(\alpha) \Gamma(\beta)} = \frac{\Gamma(\alpha - 1)}{\Gamma(\alpha)} \cdot \frac{\Gamma(\alpha + \beta)}{\Gamma(\alpha + \beta - 1)} = \frac{\alpha + \beta - 1}{\alpha - 1},
$$

using $\Gamma(z + 1) = z \Gamma(z)$ twice. This agrees with (b). For $\alpha \le 1$ the kernel is not integrable near 0 and $\mathrm{E}(1/X) = \infty$, which is why (a) requires $\alpha > 1$.
