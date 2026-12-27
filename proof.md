# Which flat plate has the least edgewise Stokes drag?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A shape question with partial results for review.

## 1. A small but strict improvement

Take a no-slip plate of zero thickness in an unbounded three-dimensional Newtonian fluid. It translates in its own plane, with no rotation. Fix the area at $\pi$, viscosity and speed at one. Allow any compact convex planar outline with interior; optimize its orientation too. We ask for the sharp minimum $D_*$ of the opposing force component and an optimal shape.

Our bounds are
$$
 9.81209<D_*<10.39573 .
$$
We show the minimum is attained, and that **no ellipse attains it**. All ellipses have drag above $10.39665$. A smooth strictly convex example that beats them is given in §9. Its actual drag is not evaluated exactly.

\begin{center}
\includegraphics[width=0.99\linewidth]{outlines.png}
\end{center}

The right panel shows the difference of the distances from the origin to the two supporting lines with a common outward normal, magnified by 1000. The comparison uses rational inequalities rather than resolution of these outlines in a fluid simulation.

\newpage

## 2. Physical model

Write $K$ for the plate in the plane $x_3=0$, and $e=(1,0)$ for the direction of motion. Use the weak dissipation definition
$$
 D(K)=\inf_{u}\int_{\mathbb R^3}|\nabla u|^2\,dX ,
$$
where $u$ is in the homogeneous energy space $\dot H^1(\mathbb R^3;\mathbb R^3)$ with its decaying $L^6$ representative, $\nabla\cdot u=0$ and the planar trace equals $(e,0)$ almost everywhere on $K$.

The two faces have the same prescribed velocity. The boundary of the planar convex set has area zero and no extra edge condition is imposed. The trace is local Sobolev trace. The constraints are closed in the energy norm and feasible: take the curl of a compactly supported smooth cutoff times $((e,0)\times X)/2$, with cutoff one near the plate. The minimum therefore exists and is unique. Variation with divergence-free test fields off the plate gives the steady Stokes equations there. In the full energy space solenoidality also gives
$$
 2\int|\operatorname{sym}\nabla u|^2=\int|\nabla u|^2
$$
by Fourier transform. The dissipation is the towing power, equal to the drag component at unit speed. There is no requirement that the transverse force or holding torque vanish.

This problem is motivated in part by the link to slip over dilute arrays of pillars [1]. It differs from fixed-volume shape optimization for three-dimensional bodies [2]. The drag of a body without thickness has also been studied via capacity estimates [3]. We do not assume a scalar electrostatic model for the tangential flow.

\newpage

## 3. Dual formula

Use real vector densities $f\in C_c^\infty(\operatorname{int}K;\mathbb R^2)$ and define
$$
 \mathcal I(f)=\iint f(x)^\top
 \frac{I_2+\widehat r\widehat r^\top}{|r|}
 f(y)\,dx\,dy,\qquad r=x-y,\quad \widehat r=r/|r|.
$$
Then, with $F=\int f$,
$$
 D(K)=8\pi\sup_{f\ne0}\frac{(e\cdot F)^2}{\mathcal I(f)}. \tag{1}
$$
In particular signed force densities and both planar components are allowed.

To see this, test the velocity trace against smooth three-component densities in the plate interior. Their continuous functionals on the solenoidal energy space have Riesz representers. The orthogonal complement of their closed span consists exactly of fields with zero trace on the plate. The minimizing velocity belongs to the span closure, since one can subtract any component in that orthogonal complement. Its squared norm is the supremum of squared pairings divided by the squared representer norm; finite linear combinations correspond to a single test density.

For a planar density the representer is the free-space Stokes single layer. The kernel is the inverse Fourier transform of
$$
 \frac{1}{|k|^2}\left(I_3-\frac{kk^\top}{|k|^2}\right).
$$
With the transform using $e^{-ik\cdot X}$ this gives $(I_3+\widehat X\widehat X^\top)/(8\pi|X|)$, for instance by differentiating the biharmonic fundamental solution $-|X|/(8\pi)$ and using the Newton kernel. Restricting source and observation to the plane drops all cross terms with the third component. Normal test forces therefore add nonnegative energy without helping the numerator.

\newpage

## 4. Resolving the energy into line projections

For $n=(\cos\theta,\sin\theta)$ define
$$
 R_n f(t)=\int_{x\cdot n=t} f(x)\,d\ell(x),
 \qquad A_n=2I_2-nn^\top .
$$
The projection formula is
$$
 \mathcal I(f)=\frac12\int_0^{2\pi}\int_{\mathbb R}
 (R_n f)^\top A_n(R_n f)\,dt\,d\theta . \tag{2}
$$
Indeed the middle integration pairs points on a common line. Write their difference as $s n^\perp$ and integrate in $s,\theta$. This gives twice planar area divided by the length of the difference, while $A_n=I_2+\widehat r\widehat r^\top$ on this line. Fubini is justified by absolute integrability of the local $1/|r|$ singularity for smooth compactly supported functions.

As a normalization check, take the Fourier transform in $t$ with the same convention as §3. The transform of $R_n f$ is the restriction of the planar transform to $\rho n$. Thus the planar energy multiplier in (2) is $2\pi A_n/|\xi|$, $n=\xi/|\xi|$. On the other hand integrating the three-dimensional solenoidal multiplier in §3 over $k_3$ with factor $1/(2\pi)$ gives the tangential block $A_n/(4|\xi|)$ and the normal entry $1/(4|\xi|)$. The tangential block is exactly the multiplier of $\mathcal I/(8\pi)$, verifying the representer norm directly. These norms are finite and positive for nonzero test densities.

\newpage

## 5. A width bound with a rigidity property

Let $[l(n),u(n)]$ be the projection of $K$ onto $n$, with width $W=u-l>0$ and midpoint $m=(u+l)/2$. Define
$$
 M(K)=\frac12\int_0^{2\pi}\frac{A_n}{W(n)}\,d\theta .
$$
Since each projected density integrates to $F$, (2) gives
$$
 \mathcal I(f)\ge F^\top M(K)F,\qquad
 D(K)\le 8\pi\,e^\top M(K)^{-1}e . \tag{3}
$$
The slack in the first inequality is exactly (2) with the projected density replaced by its difference from $F/W$ on the projection interval and zero elsewhere. The second inequality uses the maximum of a linear functional squared on the ellipsoid of the matrix $M(K)$.

**If the upper drag bound is sharp for a plate, that plate is an ellipse.** To prove this, take an optimizing sequence in (1) normalized by $F_1=1$. The infimum of $\mathcal I$ with this normalization is then the minimum of $F^\top M F$ with the same constraint. The slack must tend to zero. Since $A_n\succeq I_2$, the first component projections converge in joint $L^2(dt\,d\theta)$ to the uniform densities $1/W$ on their intervals.

Take the first and second scalar moments in $t$. The supports lie in a bounded interval independent of $n$, so the convergence holds for these moments in $L^2(d\theta)$. Each first moment is linear in $n$, each second moment quadratic, by integration on the original plate. These finite-dimensional spaces are closed. Hence $m(n)$ is linear and $m(n)^2+W(n)^2/12$ is quadratic. Continuity makes these identities valid everywhere.

\newpage

## 6. Exactness for ellipses

Continuing §5, $(W/2)^2$ is a positive definite quadratic form on unit directions. Thus the support function $u=m+W/2$ is that of a translated ellipse. A compact convex body is determined by its support function, proving the claim.

Conversely the unit disk admits a probability with all one-dimensional projections uniform on $[-1,1]$: project normalized surface area on the unit sphere onto its equatorial plane. The uniformity follows by integrating spherical zones. Under an affine bijection to an ellipse all projections remain uniform on the corresponding projection intervals.

For use in (1) first contract the ellipse by a factor $\lambda<1$ about its center and then convolve this probability with a smooth unit mollifier of sufficiently small support. Multiply by any constant vector $F$. Each projected probability before smoothing is uniform on an interval of length $\lambda W$. Smoothing cannot increase its squared $L^2$ norm. Thus the energy of this admissible smooth test is at most $F^\top M F/\lambda$. Letting $\lambda\uparrow1$ proves equality in (3) for ellipses.

### Orientation

For semiaxes $a\ge b>0$, take the major axis horizontal. Reflection symmetry makes $M$ diagonal. Put
$$
 h(\theta)=W/2=\sqrt{a^2\cos^2\theta+b^2\sin^2\theta}.
$$
The difference $M_{11}-M_{22}$ is proportional to the average of $-\cos(2\theta)/h(\theta)$, nonnegative by pairing exchanged sine and cosine. Indeed the negative contribution occurs at larger $h$. Rotating the ellipse rotates this matrix, so the smallest drag uses its larger eigenvalue, i.e. translation along the major axis. The circle is indifferent to orientation.

\newpage

## 7. Optimizing every ellipse

With $\langle\cdot\rangle$ the uniform angular average, for a centered body symmetric about both axes we have
$$
 M_{11}=\frac{\pi}{4}\left\langle
 \frac{3-\cos(2\theta)}{h(\theta)}\right\rangle.
$$
Here $h=W/2$ is its support function. Thus $D$ is at most 32 divided by this average, exactly so for ellipses. The unit disk gives $32/3$.

At area $\pi$ we have $ab=1$. Parametrize the aligned ellipses by
$$
 q=(a-b)/(a+b),\qquad
 h=|1+q e^{2i\theta}|/\sqrt{1-q^2},\quad 0\le q<1 .
$$
To minimize their drag, maximize the average, which equals
$$
 H(q)=\sqrt{1-q^2}\,F(q),\qquad
 F(q)=\sum_{j=0}^{\infty}
 \left(3c_j^2+q c_j c_{j+1}\right)q^{2j},
 \quad c_j=4^{-j}\binom{2j}{j}.
$$
Indeed expand $(1+q e^{2i\theta})^{-1/2}$ and its conjugate by the binomial theorem. The constant Fourier term in the product uses equal indices, and multiplying by $-\cos(2\theta)$ selects the two adjacent diagonals with a positive net contribution. Series operations are justified by absolute locally uniform convergence, including after differentiation, on $|q|<1$.

The elliptic optimum can be located without assuming unimodality from a scan. Its derivative has a sign pattern that gives a global certificate with very few terms.

\newpage

## 8. A rational global ellipse certificate

The sign of $H'$ equals that of $G=(1-q^2)F'-qF$. Using $c_{j+1}/c_j=(2j+1)/(2j+2)$ gives the coefficients
$$
\begin{aligned}
 [q^0]G&=1/2,\\
 [q^{2j+1}]G&=-3c_j c_{j+1}\qquad (j\ge0),\\
 [q^{2j}]G&=-c_j^2\left(1+\frac1{2j-1}-\frac1{2j+2}\right)
 \quad (j\ge1).
\end{aligned}
$$
Thus $G$ is strictly decreasing on $[0,1)$. The truncations $F_N,G_N$ retaining degrees less than $2N$ satisfy, for $N\ge1$,
$$
 0\le F-F_N\le 4R,\qquad -5R\le G-G_N\le0,\qquad
 R=q^{2N}/(1-q^2)
$$
by $0<c_j\le1$.

For $N=20$ the script rational.py checks $G_N(l)-5R(l)>0$ and $G_N(u)<0$ at
$$
 l=296459/10^6,\qquad u=296460/10^6.
$$
They bracket the unique maximizer. For the upper bound on $H$ throughout this bracket take $\sqrt{1-l^2}(F_N(u)+4R(u))$ using positivity of the coefficients of $F$. For a lower bound on the maximum take $\sqrt{1-l^2}F_N(l)$. After squaring, the rational comparisons give
$$
 10.39665<\min_{\text{ellipses of area }\pi} D<10.39668 .
$$
In particular the estimate covers arbitrary eccentricity and orientation, not just nearby ellipses.

\newpage

## 9. A better convex plate

Before area normalization take the support function
$$
 h_0(\theta)=1+\frac{29}{100}\cos(2\theta)
 -\frac1{60}\cos(4\theta)+\frac1{500}\cos(6\theta).
$$
Write $u=\cos(2\theta)$. The radius of curvature is
$$
 h_0+h_0''=0.75-0.66u+0.50u^2-0.28u^3.
$$
Its derivative in $u$ is everywhere negative by its discriminant and leading sign, and its value at one is $0.31$. This gives a smooth strictly convex body. Indeed the parametrization $h_0 n+h_0' n^\perp$ has derivative $(h_0+h_0'')n^\perp$ and each supporting normal achieves its maximum exactly at the corresponding parameter, by the sign of the projected derivative.

Its area divided by $\pi$ is
$$
 d=\langle h_0^2-(h_0')^2\rangle
 =1-\frac12\left[3(29/100)^2+15/60^2+35/500^2\right]
 =\frac{261509}{300000}
$$
by the area integral along the parametrized boundary. Use the normalized support $h=h_0/\sqrt d$.

This body is symmetric in both axes. Its squared support has a nonzero twelfth harmonic, unlike any centered ellipse. It is thus not an equality case of (3). Nevertheless the bound goes in the direction needed for a certified improvement:
$$
 D(K)\le U(K):=
 \frac{32}{\sqrt d\ \langle (3-u)/h_0\rangle}.
$$
No solution for the surface force density on the new plate is required.

\newpage

## 10. Certifying the improvement

As a polynomial in $u$, $h_0=1+r$ with
$$
 r= \frac{1}{60}+
 \left(\frac{29}{100}-\frac3{500}\right)u
 -\frac{u^2}{30}+\frac{4u^3}{500}.
$$
Use the original cosine series to see $|r|<1/3$. The pointwise remainder in
$$
 \frac{3-u}{1+r}=(3-u)\sum_{j=0}^{15}(-r)^j+
                         (3-u)\frac{r^{16}}{1+r}
$$
is nonnegative and at most $6/3^{16}$. Compute the average of the polynomial part by replacing $u^{2k}$ by $\binom{2k}{k}/4^k$ and odd powers by zero. These are the uniform cosine moments.

The script checks the resulting two squared rational inequalities:
$$
 10.39571<U(K)<10.39573 .
$$
The value on the left bounds the **projection estimate** from below. It need not bound the true drag from below. The right inequality and §8 imply
$$
 D(K)<10.39573<10.39665< D(\text{any equal-area ellipse}).
$$

### Stability of the conclusion

The strict gap and monotonicity of the dissipation with respect to set inclusion give a neighborhood of shapes beating all ellipses. Indeed any convex plate of the same area contained in $(1+\delta)K$ has drag at most $(1+\delta)D(K)$ by scaling. One can take $\delta=1/20000$ in this test. The example thus does not rely on infinitely precise tuning of a boundary profile.

\newpage

## 11. A scalar comparison for the opposite bound

For a planar convex body $A$ of positive area put
$$
 \mathcal J(g)=\iint\frac{g(x)g(y)}{|x-y|}\,dx\,dy,
 \qquad
 \mathcal C(A)=\sup_{0\ne g\in C_c^\infty(\operatorname{int}A)}
                 \frac{(\int g)^2}{\mathcal J(g)}.
$$
Here and below test functions are real. The scalar version of (2) has multiplier $2\pi/|\xi|$ and angular weight one in place of $A_n$. For a unit disk the uniform projection argument gives $\mathcal C=2/\pi$: for unit total mass the minimal energy in the sense of an infimum is $(1/2)(2\pi)(1/2)=\pi/2$. The approximation in §6 applies without change.

In this normalization the isocapacitary inequality gives
$$
 \mathcal C(A)\ge 2/\pi\qquad(|A|=\pi).
$$
For clarity, use the homogeneous half-order space on the plane with squared norm
$$
 \frac{1}{(2\pi)^2}\int \frac{|\xi|}{2\pi}|\widehat v(\xi)|^2\,d\xi .
$$
By Fourier duality the squared dual norm of $g$ is exactly $\mathcal J(g)$. The closed span argument of §3 now identifies $\mathcal C(A)$ with the infimum of this squared norm of $v$ equal to one almost everywhere on $A$. Smooth cutoff functions show feasibility. Local trace issues on the boundary are unnecessary: $\dot H^{1/2}(\mathbb R^2)$ embeds in $L^4$, and equality is tested inside $A$.

\newpage

## 12. Rearrangement and anisotropy

To justify the scalar comparison in §11, clip a competitor to $[0,1]$ and take its symmetric decreasing rearrangement. Neither operation increases its energy: for clipping use the Gagliardo difference integral, equivalent up to a fixed positive constant to the stated Fourier form, and for rearrangement use the fractional Pólya–Szegő inequality [4, §2.3]. The rearrangement equals one almost everywhere on the disk of equal area, since the plateau already has at least that measure. Thus the disk comparison uses the same almost-everywhere convention as our duality argument.

The tangential vector energy for density $(g,0)$ has multiplier
$$
 \frac{2\pi}{|\xi|}(1+t),\qquad t=\xi_2^2/|\xi|^2 .
$$
Choose the area-preserving map $L=\operatorname{diag}(\sqrt{3/5},\sqrt{5/3})$. The energy $\mathcal J(g\circ L^{-1})$ has multiplier in the original frequency variable $2\pi/|L^{-\top}\xi|$. Hence the square of the ratio of multipliers is
$$
 (1+t)^2\left(\tfrac53(1-t)+\tfrac35 t\right)
 \le c^2=\frac{68921}{25920}.
$$
The maximum on $[0,1]$ is at $17/24$ by differentiation. Comparing the Fourier energies, not just the physical kernels at individual separations, makes this inequality valid also for signed tests.

Using only the indicated first-component tests in (1) gives
$$
 D(K)\ge \frac{8\pi}{c}\mathcal C(LK)
 \ge\frac{16}{c}>9.81209.
$$
The loss in this lower bound includes the replacement of an anisotropic multiplier by a single elliptical one; it is not presented as sharp.

\newpage

## 13. Existence of an optimal plate

To control very elongated convex shapes, let $L$ now denote diameter. Put a diameter on the horizontal axis by a rigid motion for this geometric estimate. Every point projects between the endpoints; otherwise it would have distance greater than $L$ from one of them. Its height in absolute value is at most $2\pi/L$ by the triangle spanned with the diameter.

Take constant density $e/\pi$ on the plate in (1), keeping $e$ the actual direction of motion. This is allowed by approximation with uniformly bounded interior smooth cutoffs converging almost everywhere, since the kernel singularity is integrable on bounded sets. The total force is $e$. Since the kernel has operator norm $2/|r|$, its energy is at most
$$
 \frac2{\pi}\int_{[-L,L]\times[-h,h]}\frac{dr}{|r|},
 \qquad h=4\pi/L .
$$
For $L>h$ the central square costs at most $2\pi\sqrt2\,h$ by a circumscribing disk. The rest costs at most $4h\log(L/h)$. Thus the energy of this test tends to zero, forcing drag to diverge uniformly as diameter tends to infinity.

Translate a minimizing sequence to meet the origin. It now has bounded diameter and has a subsequence converging in Hausdorff distance by convex compactness. Its convex limit $K$ has area $\pi$ by continuity of area and therefore has an inball of radius $r>0$. Center coordinates there. If $K_j$ is within distance $\epsilon<r$ of $K$, support function comparison gives
$$
 (1-\epsilon/r)K\subset K_j\subset(1+\epsilon/r)K .
$$
By monotonicity from §2 and the scaling $D(\lambda K)=\lambda D(K)$ by change of variables, drag converges as well. This proves attainment without asserting any smoothness of a minimizing boundary.

\newpage

## 14. Independent numerical comparison

The auxiliary script quadrature.py uses a semiaxis integral for the aligned ellipse,
$$
 D=\frac{16\pi}{\displaystyle
 \int_0^\infty\frac{2(1+a^2/(a^2+t^2))}
 {\sqrt{(a^2+t^2)(b^2+t^2)}}\,dt}.
$$
For a direct check substitute $t=b\tan\theta$. The integral becomes
$$
 2\int_0^{\pi/2}\frac{1+a^2\cos^2\theta/h^2}{h}\,d\theta.
$$
The difference $a^2\cos^2\theta/h^3-\sin^2\theta/h$ is the derivative of $\sin\theta\cos\theta/h$. Its integral vanishes, giving precisely §7. This tests the ellipse calculation without the binomial series. For the trial plate we independently integrate the support area and the projection bound without truncating the reciprocal.

At both 32 and 64 decimal digits the results agree numerically:
$$
\begin{aligned}
 q_{\rm opt}&\simeq0.296459235147,\\
 D_{\rm ellipse}&\simeq10.396661957758,\\
 U(K_{\rm trial})&\simeq10.395721226870 .
\end{aligned}
$$
These decimal checks are not interval proofs. Only the rational inequalities in §§8–10 are used for the strict comparison. An early floating-point minimization gave a tentative parameter bracket with its upper end slightly too low. The exact sign test rejected it. The distributed script includes that bracket and three altered plate calculations as negative controls.

\newpage

## 15. What remains open in this proposal

The infimum is attained over compact convex plates, and every minimizing plate lies outside the elliptical family. Neither the projection optimization nor the scalar capacity comparison identifies the sharp value or the minimizing shape. A solution should prove a global lower bound attained by an explicitly specified plate, or an equivalent characterization that determines the shape and value without leaving the original shape minimization unresolved.

One difficulty is that the first two moments already prevent the independent uniform projection densities from being simultaneously realized on any nonellipse. Further moment consistency may be useful in computing tighter shape-specific estimates. Improving an upper certificate alone would not prove global optimality.

### Sources

[1] O. Schnitzer and E. Yariv, [Small-solid-fraction approximations for the slip-length tensor of micropillared superhydrophobic surfaces](https://doi.org/10.1017/jfm.2018.187), J. Fluid Mech. (2018), abstract. Links the leading term to translation of a flattened disk having the pillar shape and illustrates the elliptical case.

[2] C. Moreau, K. Ishimoto and Y. Privat, [Shapes optimising grand resistance tensor entries for a rigid body in a Stokes flow](https://arxiv.org/abs/2207.06023v1) (2022), discussion of the volume constraint and resistance optimization.

[3] D. Bresch, [On bounds of the drag for Stokes flow around a body without thickness](https://dml.cz/handle/10338.dmlcz/118965), Comment. Math. Univ. Carolin. 38 (1997), 665–679. See the capacity comparison in the bounded-container setting.

[4] E. Cinti, R. Ognibene and B. Ruffini, [A quantitative stability inequality for fractional capacities](https://arxiv.org/abs/2107.08257v2), (1.7) and §2.3 on rearrangement. We need only the ordinary isocapacitary comparison, not a quantitative stability constant.
