# Continuous and depth-constrained pressure extrema

## Model and results

Use number density in fm⁻³, pressure in MeV fm⁻³ before conversion, and energy
per baryon in MeV. The anchor is \((n_a,P_a,e_a)=(0.176,2.163,966-2.163/0.176)\).
The successive endpoints are \(n_1=10^{14.7}/(1.66\cdot10^{15})\),
\(n_2=50/83\), \(n_b=84/83\). The target \(n_*=28/83\) lies between the two
knots. Write \((\alpha,\beta,\gamma)\in[1.4,5]\times[1,5]^2\) for the three
indices, \(C=0.1602176634\) for the conversion to 10³⁴ dyn cm⁻², and

\[
A=\log(n_1/n_a)>0,\quad B=\log(n_*/n_1)>0,\quad
T=C P(n_*)=C P_a\exp(A\alpha+B\beta).
\]

Require \(3.99\le P(0.24)\le8.15\), \(1.8\le T\le6.2\), and
\(64\le C P(n_b)\le169\). All tests are simultaneous deterministic cuts.

**Results.** The continuous minimum is 1.8 and the maximum is in
\((5.18727380738668,5.18727380738669)\). The tightest official tree enclosure,
after outward rounding, is \([1.800000,5.187275]\). Its width **3.387275** is
one unit of \(10^{-6}\) wider than the outward grid hull of the true extrema.

## Energy and causality

For index \(g\), left state \((n_i,P_i,e_i)\), and \(t=\log(n/n_i)\), propagate

\[
P=P_i e^{gt},\qquad e=e_i+\frac{P_i}{n_i}I(g,t),\qquad
I(g,t)=\int_0^t e^{(g-1)u}\,du.
\]

Thus \(I=(e^{(g-1)t}-1)/(g-1)\) for \(g\ne1\), and \(I=t\) at 1. The
integral increases with the index. All states have positive pressure and
energy, \(dP/dn=gP/n>0\) and \(d(ne)/dn=e+P/n>0\). The sound-speed ratio

\[
q=\frac{gP}{ne+P},\qquad \frac{dq}{d\log n}=q(g-1-q)
\]

is monotone or constant on each segment by uniqueness for this scalar ODE.
Checking both endpoints of every segment therefore enforces \(0\le q\le1\)
throughout, including both sides at each knot.

## Continuous extrema

For the lower cut take \(\beta=4,\ \gamma=2.5\) and
\(\alpha=(\log(1.8/(CP_a))-4B)/A\). Then \(T=1.8\) identically. The remaining
pressures are about 4.32001028 and 66.95663222 (low and converted high), and
all six sound speeds squared are below 0.654.

For the upper bound define

\[
\alpha_0=\frac{\log(8.15/P_a)}{\log(0.24/n_a)}.
\]

The low-pressure cut implies \(\alpha\le\alpha_0\). At this \(\alpha_0\), let
\(\beta_0\) be the root of \(q_2(n_2^-)=1\). The following comparisons prove
that these two active constraints suffice for global maximality.

1. **Fixed first index.** Raising the second index raises the endpoint sound
   ratio strictly. Indeed, write \(q_2=\beta/(1+n_2 e_2/P_2)\). In
   \(e_2/P_2=e_1/P_2+\int_{n_1}^{n_2}(n/n_2)^\beta\,dn/n^2\), both terms
   decrease, while the numerator increases. This also proves root uniqueness.
2. **Fixed target pressure.** Increasing \(\alpha\) forces a decrease of
   \(\beta\). Up to \(n_1\) the pressure increases pointwise away from the
   anchor. From \(n_1\) through \(n_*\) use
   \(P(n)=P(n_*)(n/n_*)^\beta\): it too increases before the fixed target.
   Hence \(e_*\) increases, since \(de/dn=P/n^2\). Beyond \(n_*\), \(P_2\)
   decreases and
   \[
   e_2/P_2=e_*/P_2+\int_{n_*}^{n_2}(n/n_2)^\beta\,dn/n^2
   \]
   increases. The endpoint sound ratio consequently decreases.

Suppose \(T>T(\alpha_0,\beta_0)\). Moving at fixed \(T\) to \(\alpha_0\)
leaves \(\beta'=(\log(T/(CP_a))-A\alpha_0)/B>\beta_0\), with
\(\beta'\le\beta\le5\). Even this most favorable pair has \(q_2(n_2^-)>1\)
by comparison 1. By comparison 2 the original pair fails as well. No choice of
third index can change this test.

The sign change of \(q_2-1\) is certified between 3.58471679916641858552 and
3.58471679916641858553. With \(\gamma=2\) the high pressure is approximately
117.01252. In segment order the six ratios are approximately
\((0.05441,0.29515,0.24737,1,0.55792,0.67951)\). The root and low-cut
equalities hold by definition. `continuous_extrema` verifies every other
inequality over the whole bracket, so the upper bound is attained.

## Lower bound for all permitted trees

`depth_bound` verifies two further points using 60-place intervals. Unlike the
active-constraint extrema these points are rational decimals strictly inside
all pressure and sound cuts.

| Indices | Low pressure | Target \(T\) | Converted high | Largest \(q\) |
|---|---:|---:|---:|---:|
| (2.23037448, 4, 2.5) | 4.32001029 | 1.80000000364748 | 66.95663235 | 0.65330375 |
| (4.27696502, 3.584716798, 2) | 8.14999999 | 5.18727379637407 | 117.01252328 | 0.99999999790 |

The first point forces the lower endpoint to round to at most 1.800000. The
upper point must belong to a retained leaf. The verifier rejects only whole
infeasible boxes; on a retained leaf **only the target cut** clips the target
range. Thus even if the upper corner itself violates another constraint, the
leaf upper bound must be at least its pressure, capped at 6.2.

For an axis \([l,u]\) containing the coordinate \(v\) of the upper point, the
least possible dyadic upper face after \(k\) splits is

\[
U_k=l+(u-l)2^{-k}\left\lceil\frac{(v-l)2^k}{u-l}\right\rceil.
\]

All positions for axes one and two and counts 0 through 48 are checked with
exact fractions to be nonintegral. Faces cannot increase on refinement. Since
\(T\) increases in both indices and is independent of the third, any path of
depth at most 48 can only lower its upper bound by spending all remaining
splits on the first two axes. It suffices to minimize over 49 allocations,
irrespective of split ordering, other leaves, or the total node limit.

The unique minimum is at \((24,24)\), where the upper-corner pressure lies
in \((5.18727407228315,5.18727407228316)\). The cap 6.2 cannot reduce the
minimum. Every permitted tree therefore rounds its upper endpoint to at least
5.187275. This argument applies to the specified leaf evaluator, not to an
arbitrary solver that contracts a box using additional inequalities.

## Attainment by a small cover

The search bisects the wider of the first two index intervals, choosing the
first on ties. It needs only three stopping conditions:

- the upper target corner is below 5.187275;
- the minimum low-density pressure exceeds 8.15;
- \(\beta_{\min}P_{2,\min}>n_2 e_{2,\max}+P_{2,\max}\), so the whole leaf is acausal.

Monotonicity of \(I\) and positivity of every factor justify the endpoint
bounds. The lower target limit follows from the cut. The standalone verifier
reconstructs the full preorder tree with rational midpoints and proves one of
these conditions at every leaf. The witness \((3,3,3)\) passes all nine tests.
The official evaluator retains 112 of 247 leaves and returns an unrounded
hull with upper endpoint approximately 5.18727491380214. It rounds to the
lower bound just proved. The 493 nodes and maximum depth 46 are within the
limits of 16,383 and 48.
