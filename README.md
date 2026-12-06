# The Vallés Eight-Toss Conjecture

[![DOI](https://zenodo.org/badge/github/1486125386.svg)](https://doi.org/10.5281/zenodo.24902831)

Computational evidence, exact rational tables, and verification scripts for the **Vallés Eight-Toss Conjecture** (*Valles Eight-Toss Conjecture*) on the expected longest consecutive run in unrestricted versus balanced binary words.

---

## Overview

Consider $2n$ fair coin tosses represented as a binary word $w \in \{0,1\}^{2n}$, and let $L(w)$ be the length of the longest consecutive run of identical outcomes ($0$s or $1$s). Define two expectations:

* **Unrestricted expectation ($A_n$):** The average longest run across all $2^{2n}$ binary words of length $2n$.
* **Balanced expectation ($B_n$):** The average longest run across all $\binom{2n}{n}$ balanced binary words containing exactly $n$ zeros and $n$ ones.

### Conjecture Statement
Let $D_n = A_n - B_n$ be the difference between the unrestricted and balanced expected longest runs. For every integer $n \ge 1$:

$$D_n = A_n - B_n \le \frac{119}{160} = 0.74375$$

with equality **if and only if $n = 4$** ($2n = 8$ coin tosses), where:

$$A_4 = \frac{107}{32} = 3.34375, \qquad B_4 = \frac{13}{5} = 2.60000, \qquad D_4 = \frac{119}{160} = 0.74375.$$

Exact rational verification confirms that $D_n$ is strictly unimodal—increasing for $1 \le n \le 4$ and strictly decreasing ($D_{n+1} < D_n$) for all $4 \le n \le 100$.

---

## Exact Values for Small $n$

| $n$ | Tosses ($2n$) | Unrestricted $A_n$ | Balanced $B_n$ | Difference $D_n = A_n - B_n$ | Decimal $D_n$ |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 2 | $3/2$ | $1$ | $1/2$ | `0.500000` |
| 2 | 4 | $9/4$ | $5/3$ | $7/12$ | `0.583333` |
| 3 | 6 | $23/8$ | $11/5$ | $27/40$ | `0.675000` |
| **4** | **8** | **$107/32$** | **$13/5$** | **$119/160$** | **`0.743750`** |
| 5 | 10 | $479/128$ | $191/63$ | $5741/8064$ | `0.711930` |
| 6 | 12 | $1045/256$ | $715/210$ | $1817/2688$ | `0.675967` |

---

## Repository Contents

* `Valles_Eight_Toss_Conjecture.pdf` — Exploratory note stating the conjecture, dynamic programming recurrences, and numerical verification up to $n = 100$.

---

## Citation

If you reference this conjecture or use the computational data, please cite:

> Vallés Ramírez, Juan (2026). *The Vallés Eight-Toss Conjecture: Maximal Expectation Gap Between Unrestricted and Balanced Binary Words*. Zenodo. 
