---
layout: page
---

# STAT 201A Homework 4 Solutions

Numbers such as (3.2.2) and Exercise 3.3 refer to Casella & Berger (C&B). The tools used most often are

- **Series.** For $\lvert q \rvert < 1$: $\sum_{x=0}^{\infty} q^x = \frac{1}{1 - q}$, $\sum_{x=1}^{\infty} x q^{x} = \frac{q}{(1 - q)^2}$, and $-\log(1 - q) = \sum_{x=1}^{\infty} \frac{q^x}{x}$.
- **Gamma kernel (3.3.8).** $\int_0^{\infty} x^{\alpha - 1} e^{-x/\beta}\, dx = \Gamma(\alpha) \beta^{\alpha}$, with $\Gamma(\alpha + 1) = \alpha \Gamma(\alpha)$ and $\Gamma(\frac{1}{2}) = \sqrt{\pi}$.
- **Poisson approximation.** If $n$ is large, $p$ is small, and $np = \lambda$ is moderate, then binomial($n$, $p$) probabilities are close to Poisson($\lambda$) probabilities (Example 2.3.13 and §3.2, illustrated in Example 3.2.5).

The numerical answers were checked by direct computation in Python (exact binomial and hypergeometric sums, numerical integration).

---

**1. (C&B Exercise 3.3)** The flow of traffic at certain street corners can sometimes be modeled as a sequence of Bernoulli trials by assuming that the probability of a car passing during any given second is a constant $p$ and that there is no interaction between the passing of cars at different seconds. If we treat seconds as indivisible time units (trials), the Bernoulli model applies. Suppose a pedestrian can cross the street only if no car is to pass during the next 3 seconds. Find the probability that the pedestrian has to wait for exactly 4 seconds before starting to cross.

**Solution.**

Number the seconds $1, 2, 3, \dots$ from the pedestrian's arrival, and let $C_j$ be the event that a car passes in second $j$. The pedestrian can start after waiting $k$ seconds if and only if no car passes in seconds $k + 1$, $k + 2$, $k + 3$. So the pedestrian waits exactly 4 seconds if and only if

1. no car passes in seconds 5, 6, 7 (crossing can start after 4 seconds), and
2. crossing could not start after $k = 0, 1, 2, 3$ seconds, that is, each of the windows $\lbrace 1, 2, 3 \rbrace$, $\lbrace 2, 3, 4 \rbrace$, $\lbrace 3, 4, 5 \rbrace$, $\lbrace 4, 5, 6 \rbrace$ contains a car.

Given condition 1, seconds 5 and 6 are empty, so the window $\lbrace 4, 5, 6 \rbrace$ contains a car only if a car passes in second 4. A car in second 4 also takes care of the windows $\lbrace 2, 3, 4 \rbrace$ and $\lbrace 3, 4, 5 \rbrace$. The remaining requirement is that the window $\lbrace 1, 2, 3 \rbrace$ contains at least one car. Hence

$$
\lbrace \text{wait exactly 4 seconds} \rbrace = \big( C_1 \cup C_2 \cup C_3 \big) \cap C_4 \cap C_5^c \cap C_6^c \cap C_7^c .
$$

The four pieces involve disjoint sets of seconds, so by independence

$$
P(\text{wait exactly 4 seconds}) = \big[ 1 - (1 - p)^3 \big] \cdot p \cdot (1 - p)^3 .
$$

*Check.* Enumerating all $2^7$ car/no-car patterns for seconds 1–7 and adding the probabilities of those whose first 3-second gap starts after second 4 gives the same polynomial, $p^2 (1 - p)^3 (p^2 - 3p + 3)$; note $1 - (1 - p)^3 = p(p^2 - 3p + 3)$.

---

**2.** A commercial insecticide is advertised as being 99% effective. Suppose 2,000 insects infest a rose garden where the insecticide has been applied, and let $X$ = number of surviving insects.

- **(a)** What probability distribution might provide a reasonable model for this experiment? State your assumptions.
- **(b)** Write down, but do not evaluate, an expression for the probability that fewer than 15 insects survive, using the model in (a).
- **(c)** Evaluate a Poisson approximation to the probability in (b). Explain why the approximation is justified here.

**Solution.**

**(a)** $X \sim$ binomial($n = 2000$, $p = .01$). The assumptions are those of Bernoulli trials (§3.2):

- each insect either survives or dies;
- each insect survives with the same probability $p = .01$ (the advertised effectiveness applies to every insect);
- insects survive or die independently of one another (for example, no clustering in places the spray misses).

**(b)**

$$
P(X < 15) = \sum_{x=0}^{14} \binom{2000}{x} (.01)^x (.99)^{2000 - x}.
$$

**(c)** With $\lambda = np = 20$,

$$
P(X < 15) \approx \sum_{x=0}^{14} \frac{e^{-20}\, 20^x}{x!} = .1049.
$$

*Why it is justified.* $n = 2000$ is large, $p = .01$ is small, and $\lambda = np = 20$ is moderate, which is the setting of the Poisson limit in Example 2.3.13 and §3.2 (binomial($n$, $\lambda/n$) $\to$ Poisson($\lambda$) as $n \to \infty$). Also $\mathrm{Var}\, X = np(1 - p) = 19.8 \approx 20 = \lambda$, so the Poisson matches the binomial's first two moments almost exactly. For comparison, the exact binomial sum in (b) is .1037, so the approximation is off by about .0012.

---

**3. (C&B Exercise 3.10)** Shuster (1991) describes a number of probability calculations that he did for a court case involving the sale of cocaine. A Florida police department seized 496 *suspected* packets of cocaine, of which four were randomly selected and tested and found to actually be cocaine. The police then chose two more packets at random and, posing as drug dealers, sold the packets to the defendant. These last two packets were lost before they could be tested to verify that they were, indeed, cocaine.

- **(a)** If the original 496 packets were composed of $N$ packets of cocaine and $M = 496 - N$ noncocaine, show that the probability of selecting 4 cocaine packets and then 2 noncocaine packets, which is the probability that the defendant is innocent of buying cocaine, is

  $$
  \frac{\binom{N}{4} \binom{M}{2}}{\binom{N + M}{4} \binom{N + M - 4}{2}}.
  $$

- **(b)** Maximizing (in $M$ and $N$) the probability in (a) maximizes the defendant's "innocence probability." Show that this probability is .022, attained at $M = 165$ and $N = 331$. *(You may use software to search over $N$.)*

**Solution.**

**(a)** All draws are without replacement and at random.

- *First draw of 4.* Every subset of 4 of the $N + M$ packets is equally likely, and $\binom{N}{4}$ of them contain only cocaine. So $P(\text{4 cocaine}) = \binom{N}{4} \big/ \binom{N + M}{4}$.
- *Second draw of 2, given the first.* After 4 cocaine packets are removed, $N + M - 4$ packets remain, of which $M$ are noncocaine. Every subset of 2 is equally likely, so $P(\text{2 noncocaine} \mid \text{4 cocaine}) = \binom{M}{2} \big/ \binom{N + M - 4}{2}$.

By the multiplication rule $P(A \cap B) = P(A) P(B \mid A)$,

$$
P(\text{4 cocaine, then 2 noncocaine}) = \frac{\binom{N}{4} \binom{M}{2}}{\binom{N + M}{4} \binom{N + M - 4}{2}}.
$$

**(b)** The denominator does not depend on $M$, since $N + M = 496$. So we maximize

$$
g(M) = \binom{496 - M}{4} \binom{M}{2}, \qquad M = 2, \dots, 492.
$$

Consider the ratio of consecutive terms:

$$
\frac{g(M + 1)}{g(M)} = \frac{\binom{495 - M}{4}}{\binom{496 - M}{4}} \cdot \frac{\binom{M + 1}{2}}{\binom{M}{2}} = \frac{492 - M}{496 - M} \cdot \frac{M + 1}{M - 1}.
$$

This is at least 1 if and only if $(492 - M)(M + 1) \ge (496 - M)(M - 1)$. Expanding both sides, this becomes $491 M + 492 \ge 497 M - 496$, that is, $M \le 988/6 = 164.67$. So $g$ increases up to $M = 165$ and decreases after it, and the maximum is at $M = 165$, $N = 331$. There,

$$
\frac{\binom{331}{4} \binom{165}{2}}{\binom{496}{4} \binom{492}{2}} = .0221 .
$$

A direct search over $N = 4, \dots, 494$ gives the same maximizer; the neighbors $N = 330$ and $N = 332$ give .02208 as well, so the maximum is very flat. Even the most favorable split gives the defendant an "innocence probability" of only about 2%.

---

**4. (C&B Exercise 3.14)** A random variable $X$ has a *logarithmic series distribution* with parameter $p$ if

$$
P(X = x) = \frac{-(1 - p)^x}{x \log p}, \qquad x = 1, 2, \dots, \quad 0 < p < 1.
$$

- **(a)** Verify that this defines a legitimate probability function.
- **(b)** Find the mean and variance of $X$.

*Hint:* use the power series $-\log(1 - q) = \sum_{x=1}^{\infty} q^x / x$ for $\lvert q \rvert < 1$, and the geometric series and its derivative.

**Solution.**

Write $q = 1 - p \in (0, 1)$, so $\log p = \log(1 - q) < 0$.

**(a)** *Nonnegative.* $(1 - p)^x > 0$, $x > 0$, and $\log p < 0$, so $P(X = x) > 0$ for every $x$.

*Sums to 1.* Using $-\log(1 - q) = \sum_{x=1}^{\infty} q^x / x$ with $1 - q = p$,

$$
\sum_{x=1}^{\infty} \frac{-(1 - p)^x}{x \log p} = \frac{-1}{\log p} \sum_{x=1}^{\infty} \frac{q^x}{x} = \frac{-1}{\log p} \big( -\log p \big) = 1.
$$

**(b)** *Mean.* The factor $x$ cancels the $1/x$ in the pmf, leaving a geometric series:

$$
\mathrm{E}X = \frac{-1}{\log p} \sum_{x=1}^{\infty} q^x = \frac{-1}{\log p} \cdot \frac{q}{1 - q} = \frac{-(1 - p)}{p \log p}.
$$

*Second moment.* Now one factor of $x$ remains, and we use $\sum_{x=1}^{\infty} x q^x = q/(1 - q)^2$ (obtained by differentiating the geometric series term by term and multiplying by $q$):

$$
\mathrm{E}X^2 = \frac{-1}{\log p} \sum_{x=1}^{\infty} x q^x = \frac{-1}{\log p} \cdot \frac{q}{(1 - q)^2} = \frac{-(1 - p)}{p^2 \log p}.
$$

*Variance.*

$$
\mathrm{Var}\, X = \mathrm{E}X^2 - (\mathrm{E}X)^2 = \frac{-(1 - p)}{p^2 \log p} - \frac{(1 - p)^2}{p^2 (\log p)^2} = \frac{-(1 - p) \big[ \log p + (1 - p) \big]}{(p \log p)^2}.
$$

*Check that it is positive.* $\log p < p - 1$ for $p \ne 1$, so $\log p + (1 - p) < 0$ and the numerator is positive. Numerically, for $p = .3$ the formulas give $\mathrm{E}X = 1.938$ and $\mathrm{Var}\, X = 2.704$, matching direct summation of the pmf.

---

**5. (C&B Exercise 3.8)** Two movie theaters compete for the business of 1,000 customers. Assume that each customer chooses between the movie theaters independently and with "indifference." Let $N$ denote the number of seats in each theater.

- **(a)** Using a binomial model, find an expression for $N$ that will guarantee that the probability of turning away a customer (because of a full house) is less than 1%.
- **(b)** Use the normal approximation, with the continuity correction, to get a numerical value for $N$.

**Solution.**

**(a)** Let $X$ be the number of customers who choose theater 1, so $X \sim$ binomial($1000$, $\frac{1}{2}$) and $1000 - X$ choose theater 2. A customer is turned away if $X > N$ (theater 1 is full) or $1000 - X > N$ (theater 2 is full). So no one is turned away if and only if $1000 - N \le X \le N$, and we need

$$
P(\text{turn someone away}) = 1 - \sum_{x = 1000 - N}^{N} \binom{1000}{x} \left( \frac{1}{2} \right)^{1000} < .01 .
$$

$N$ is the smallest integer for which this holds. ($N \ge 500$ is needed, or else someone is always turned away.)

**(b)** $\mathrm{E}X = 500$ and $\mathrm{Var}\, X = 1000 \cdot \frac{1}{2} \cdot \frac{1}{2} = 250$, so $\sigma = \sqrt{250} = 15.81$. With the continuity correction, and using the symmetry of the normal about 500,

$$
P(1000 - N \le X \le N) \approx P\left( \frac{499.5 - N}{15.81} \le Z \le \frac{N + .5 - 500}{15.81} \right) = 2 \Phi\left( \frac{N - 499.5}{15.81} \right) - 1 .
$$

Requiring this to be at least .99 gives $\Phi\big( (N - 499.5)/15.81 \big) \ge .995$, so

$$
\frac{N - 499.5}{15.81} \ge 2.576 \quad \Longleftrightarrow \quad N \ge 499.5 + 2.576 \times 15.81 = 540.2 .
$$

So $N = 541$ seats. The normal approximation gives $P(\text{turn someone away}) \approx .0104$ at $N = 540$ and $.0087$ at $N = 541$. The exact binomial sum in (a) gives .0104 and .0086, so the exact answer is also $N = 541$.

Without competition one theater would need 1,000 seats. With two theaters splitting the customers, each needs only 541: the count $X$ concentrates within a few standard deviations ($\sigma \approx 16$) of 500.

---

**6. (C&B Exercise 3.24(d))** If $X \sim$ gamma$(\frac{3}{2}, \beta)$, then $Y = (X/\beta)^{1/2}$ has the *Maxwell distribution*. Derive the pdf of $Y$, verify that it is a pdf, and calculate the mean and variance of $Y$. *Hint:* for the moments, write $\mathrm{E}Y^n = \mathrm{E}(X/\beta)^{n/2}$ and recognize a gamma kernel.

**Solution.**

*Pdf.* The pdf of $X$ is $f_X(x) = \dfrac{1}{\Gamma(3/2) \beta^{3/2}} x^{1/2} e^{-x/\beta}$ for $x > 0$. The map $y = g(x) = (x/\beta)^{1/2}$ is increasing from $(0, \infty)$ onto $(0, \infty)$, with inverse $x = \beta y^2$ and $\frac{dx}{dy} = 2 \beta y$. By Theorem 2.1.5,

$$
f_Y(y) = f_X(\beta y^2) \cdot 2 \beta y = \frac{1}{\Gamma(3/2) \beta^{3/2}} \, \beta^{1/2} y \, e^{-y^2} \cdot 2 \beta y = \frac{2}{\Gamma(3/2)} y^2 e^{-y^2} = \frac{4}{\sqrt{\pi}} y^2 e^{-y^2}, \qquad y > 0,
$$

using $\Gamma(\frac{3}{2}) = \frac{1}{2} \Gamma(\frac{1}{2}) = \frac{\sqrt{\pi}}{2}$. The parameter $\beta$ cancels, since $X/\beta \sim$ gamma($\frac{3}{2}$, 1) for every $\beta$.

*It is a pdf.* $f_Y(y) > 0$ for $y > 0$. Substitute $u = y^2$, so $y = u^{1/2}$ and $dy = \frac{1}{2} u^{-1/2} du$:

$$
\int_0^{\infty} \frac{4}{\sqrt{\pi}} y^2 e^{-y^2}\, dy = \frac{4}{\sqrt{\pi}} \cdot \frac{1}{2} \int_0^{\infty} u^{1/2} e^{-u}\, du = \frac{2}{\sqrt{\pi}} \Gamma\left( \frac{3}{2} \right) = \frac{2}{\sqrt{\pi}} \cdot \frac{\sqrt{\pi}}{2} = 1 .
$$

*Moments.* For $n > -3$,

$$
\mathrm{E}Y^n = \mathrm{E}\left( \frac{X}{\beta} \right)^{n/2} = \frac{1}{\Gamma(3/2) \beta^{3/2}} \cdot \frac{1}{\beta^{n/2}} \int_0^{\infty} x^{(3 + n)/2 - 1} e^{-x/\beta}\, dx = \frac{\Gamma\big( (3 + n)/2 \big) \beta^{(3 + n)/2}}{\Gamma(3/2) \beta^{(3 + n)/2}} = \frac{\Gamma\big( (3 + n)/2 \big)}{\Gamma(3/2)},
$$

where the integral is a gamma($\frac{3 + n}{2}$, $\beta$) kernel (3.3.8). Hence

$$
\mathrm{E}Y = \frac{\Gamma(2)}{\Gamma(3/2)} = \frac{1}{\sqrt{\pi}/2} = \frac{2}{\sqrt{\pi}} \approx 1.128, \qquad \mathrm{E}Y^2 = \frac{\Gamma(5/2)}{\Gamma(3/2)} = \frac{3}{2},
$$

$$
\mathrm{Var}\, Y = \frac{3}{2} - \frac{4}{\pi} \approx .2268 .
$$

*Check.* $\mathrm{E}Y^2 = \mathrm{E}(X/\beta) = \frac{3}{2}$ directly from $\mathrm{E}X = \alpha \beta$. Numerical integration of $f_Y$ gives total mass 1, mean 1.1284, and second moment 1.5000.

---

**7. Hazard functions.** Suppose the random variable $T$ is the length of life of an object (possibly the lifetime of an electrical component or of a subject given a particular treatment). The *hazard function* $h_T(t)$ associated with $T$ is defined by

$$
h_T(t) = \lim_{\delta \to 0} \frac{P(t \le T < t + \delta \mid T \ge t)}{\delta}.
$$

- **(a)** Show that if $T$ is a continuous random variable, then

  $$
  h_T(t) = \frac{f_T(t)}{1 - F_T(t)} = -\frac{d}{dt} \log \big( 1 - F_T(t) \big).
  $$

- **(b)** If $T \sim$ exponential($\beta$), show that $h_T(t) = 1/\beta$. Relate this to the memoryless property.
- **(c)** If $T \sim$ Weibull($\gamma$, $\beta$), with pdf $f_T(t) = \frac{\gamma}{\beta} t^{\gamma - 1} e^{-t^{\gamma}/\beta}$, $t > 0$, show that $h_T(t) = (\gamma/\beta) t^{\gamma - 1}$. For which $\gamma$ is the hazard increasing in $t$, and what does that say about aging?

**Solution.**

**(a)** Assume $T$ is continuous with cdf $F_T$, and let $t$ be a point with $F_T(t) < 1$ at which $F_T$ is differentiable with $F_T'(t) = f_T(t)$ (for example, any point where $f_T$ is continuous). Since $T$ is continuous, $P(T \ge t) = P(T > t) = 1 - F_T(t)$ and $P(t \le T < t + \delta) = F_T(t + \delta) - F_T(t)$. Because $\lbrace t \le T < t + \delta \rbrace \subset \lbrace T \ge t \rbrace$, the definition of conditional probability gives

$$
\frac{P(t \le T < t + \delta \mid T \ge t)}{\delta} = \frac{1}{1 - F_T(t)} \cdot \frac{F_T(t + \delta) - F_T(t)}{\delta} \;\longrightarrow\; \frac{F_T'(t)}{1 - F_T(t)} = \frac{f_T(t)}{1 - F_T(t)} \quad \text{as } \delta \to 0 .
$$

For the second form, the chain rule gives

$$
-\frac{d}{dt} \log \big( 1 - F_T(t) \big) = -\frac{1}{1 - F_T(t)} \cdot \big( -f_T(t) \big) = \frac{f_T(t)}{1 - F_T(t)} .
$$

**(b)** For $T \sim$ exponential($\beta$), $f_T(t) = \frac{1}{\beta} e^{-t/\beta}$ and $1 - F_T(t) = e^{-t/\beta}$ for $t > 0$, so

$$
h_T(t) = \frac{\frac{1}{\beta} e^{-t/\beta}}{e^{-t/\beta}} = \frac{1}{\beta} .
$$

*Relation to memorylessness.* The memoryless property of the exponential (§3.3) says $P(T > t + s \mid T > t) = P(T > s)$: an object that has survived to time $t$ has the same distribution of remaining life as a new one. In particular, the chance of failing in the next instant $[t, t + \delta)$, given survival to $t$, cannot depend on $t$, so the hazard is constant. The converse also holds: integrating (a) from 0 gives $1 - F_T(t) = \exp\left( -\int_0^t h_T(u)\, du \right)$, so a constant hazard $1/\beta$ forces $1 - F_T(t) = e^{-t/\beta}$, the exponential.

**(c)** For $T \sim$ Weibull($\gamma$, $\beta$), the cdf is $F_T(t) = 1 - e^{-t^{\gamma}/\beta}$ for $t > 0$. (Check: $\frac{d}{dt} \big( 1 - e^{-t^{\gamma}/\beta} \big) = \frac{\gamma}{\beta} t^{\gamma - 1} e^{-t^{\gamma}/\beta} = f_T(t)$.) So $\log\big( 1 - F_T(t) \big) = -t^{\gamma}/\beta$, and by (a)

$$
h_T(t) = \frac{d}{dt} \frac{t^{\gamma}}{\beta} = \frac{\gamma}{\beta} t^{\gamma - 1} .
$$

*Monotonicity.* $t^{\gamma - 1}$ is increasing in $t$ if $\gamma > 1$, constant if $\gamma = 1$, and decreasing if $\gamma < 1$.

- $\gamma > 1$: increasing hazard, or **aging (wear-out)**. The older the object, the more likely it is to fail in the next instant, as with mechanical parts that wear.
- $\gamma = 1$: constant hazard. This is the exponential($\beta$) distribution of (b), with no aging.
- $\gamma < 1$: decreasing hazard, or "infant mortality." Objects that survive an early period are more reliable afterwards, as with electronic components that fail early from manufacturing defects. This is why such components are often run for a burn-in period before they are sold.
