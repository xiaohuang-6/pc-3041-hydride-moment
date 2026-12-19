# What would it take to reach 473 K with a binary-like hydrogen spectrum?

## Comparison at matched pressure

[PC-3041](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3041) asks why the calculated transition of cubic Li2MgH16 is so high compared with binary clathrates. There is an important pressure distinction. In [Sun et al., Phys. Rev. Lett. 123, 097001](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.123.097001), the spectrum with $\lambda=3.35$ in Fig. 3(c) is at **300 GPa**, where the reported maximum $T_c$ is 351 K. The **250 GPa** prediction is 430–473 K, the upper end at $\mu^*=0.10$. Figure 4 places the coupling near 4 at that pressure. The [supplement, pp. S2 and S8](https://journals.aps.org/prl/supplemental/10.1103/PhysRevLett.123.097001/Li-Mg-H_SI.pdf) identifies EPW and shows the anisotropic gap at 250 GPa. The approximate 1.75/1.60 split associated with 3.35 in [Pickett, pp. 23–24](https://arxiv.org/pdf/2204.05930) does not supply a pressure-matched 250 GPa split.

Here is a quantitative test of one explanation. Preserve an upper budget for the high-frequency channel from a binary at matched pressure. Give **all remaining coupling** the freedom to occupy any frequency up to 20 THz. Give the model the further advantage of allowing zero Coulomb repulsion.

Use $L$ for the total coupling ceiling, $H$ for the ceiling on one component's coupling, and $W$ for the ceiling on that component's coupling-weighted root-mean-square phonon energy in meV. Call that component the hydrogen channel for the purpose of the comparison. Only the remainder must be below 20 THz. This formulation permits overlap. No clean elemental separation in the ternary is assumed.

The hydrogen entries in [Quan, Ghosh and Pickett, Table III](https://arxiv.org/pdf/1906.02695) give $(H,W)=(2.15,130)$ for LaH10 at 250 GPa. Its tabulated total coupling is 2.46. The test increases the total budget to 4, allowing the entire excess beyond the hydrogen component to go to low-frequency modes. The proof below gives the following consequences for a linearized transition at 473 K.

* If the budgets hold in **each** Fermi-surface patch, the transition is impossible even at 423 K. Raising $L$ to 4.20 still excludes 430 K. Keeping the other two bounds fixed, reaching 473 K requires some patch to exceed total coupling 5.37. Alternatively, keeping total coupling at most 4 and hydrogen coupling at most 2.15 in every patch requires some patch to exceed 152.6 meV in hydrogen rms energy.
* If the original budgets $(4,2.15,130)$ hold **only on average**, the transition requires a patch whose phonon interaction at some nonzero Matsubara transfer exceeds its Fermi-surface mean by a factor greater than 1.209. A factor of 1.210 permits an instability at 473 K in this class. These constants bracket the optimal threshold without specifying the number of electronic bands.
* If the hydrogen coupling ceiling in each patch is instead 1.60 and $L=4$, the rms energy must exceed 174.7 meV somewhere. Even without a decomposition, for total coupling at most 4 per patch, at least one patch requires an **unnormalized** second moment above $59800\ {\rm meV}^2$.

An increase in low-frequency weight alone therefore fails under the stated local budgets. Changes of hydrogen spectral weight, hardening of relevant modes, or concentration on parts of the Fermi surface can evade this exclusion. A scalar density of states does not specify any of these quantities.

### Binary comparisons and controls

Each interval in the final column brackets the **supremum** of the linear instability temperature over the specified local budgets. The lower endpoint has an explicit admissible instability and the upper endpoint excludes every spectrum. These are counterfactual ceilings after changing the coupling budget. They are not predicted transition temperatures of the named binary crystals.

| Source of hydrogen budgets | $L$ | $H$ | $W$ (meV) | Ceiling bracket (K) |
|---|---:|---:|---:|---:|
| LaH10, 250 GPa | 4 | 2.15 | 130 | 421–423 |
| LaH10, 250 GPa | 4.20 | 2.15 | 130 | 429–430 |
| LaH10, 300 GPa | 4 | 1.58 | 154 | 435–436 |
| YH10, 300 GPa | 4 | 2.08 | 163 | 490–492 |
| Review split with LaH10 300 GPa rms | 3.35 | 1.60 | 154 | 409–411 |
| Same hydrogen budgets, higher total | 4 | 1.60 | 154 | 436–438 |

All three binary moment pairs come from the same Table III. The 300 GPa examples are sensitivity controls. The YH10 example makes a useful distinction. Unlike the LaH10 cases, those hydrogen moments **allow** 473 K after increasing the total to 4. They do not force it. The last two rows deliberately combine inputs from different systems to test the split quoted in the question. At $L=3.35,H=1.60$ even $W=188.8$ meV excludes 473 K. None of these controls supplies the missing Li2MgH16 spectrum at 250 GPa.

## Linearized model

Use the even-frequency, Fermi-surface-restricted anisotropic Migdal–Eliashberg equations with a fixed phonon spectrum, pairing and mass renormalization from the same interaction, and a repulsive term that is positive semidefinite in the weighted gap equation. See [EPW theory, equations 73–74](https://docs.epw-code.org/Theory.html) for the Fermi-surface equations. A nonnegative scalar pseudopotential with a symmetric separable frequency cutoff qualifies. Arbitrary sign-changing Coulomb matrices or asymmetric implementations need separate analysis. We test linear stability, without vertex corrections or a finite electronic bandwidth.

Take finitely many Fermi-surface patches $a$ with positive normalized weights $p_a$. The nonnegative coupling measures $\mu_{ab}$ include the final-state weights and have finite mass and second moment. Use the convention $d\mu=2\alpha^2F(E)dE/E$, including discrete lines as measures, with phonon energy $E>0$. Impose reciprocity $p_a\mu_{ab}=p_b\mu_{ba}$. Define
$$
s_{ab,k}(T)=\int\frac{E^2}{E^2+(2\pi k_B T k)^2}\,d\mu_{ab}(E),\quad
s_{a,k}=\sum_b s_{ab,k},\quad \bar s_k=\sum_a p_a s_{a,k},\quad k=0,1,\ldots .
$$
Here $\mu_a=\sum_b\mu_{ab}$ is a patch measure and $\bar\mu=\sum_a p_a\mu_a$ its mean. Coupling is the mass at transfer $k=0$. A measure obeys $(L,H,W)$ if its mass is at most $L$ and it splits as $\mu_H+\mu_M$ with
$$
h=\int d\mu_H\le H,\qquad \int E^2\,d\mu_H\le h W^2,\qquad
{\rm supp}(\mu_M)\subset (0,B],\quad B=h_{\rm Planck}\,(20\ {\rm THz}).
$$
Throughout $0<H\le L$ and $W\ge B$.

For any sequence $s$ set
$$
P(s)_{ij}=s_{|i-j|}+s_{i+j+1},\qquad
D_i(s)=2i+1+s_0+2\sum_{k=1}^i s_k,\qquad i,j\ge0.
$$
In the variable $x_{a,i}=\Delta_{a,i}/(2i+1)$ the instability form before subtraction of the repulsion is
$$
\mathcal F(x)=
\sum_{a,b}p_a\langle x_a,P(s_{ab})x_b\rangle
-\sum_{a,i}p_aD_i(s_a)|x_{a,i}|^2. \tag{1}
$$
Indeed folding positive and negative fermionic frequencies adds their contributions in the pairing kernel. The mass equation uses their difference, giving $\sum_{j\ge0}(s_{|i-j|}-s_{i+j+1})=s_0+2\sum_{k=1}^i s_k$. The $2i+1$ term is the bare Matsubara frequency in units of $\pi k_BT$. We can use real vectors by splitting real and imaginary parts. A strictly negative upper bound proportional to $\sum_{a,i}p_a(2i+1)x_{a,i}^2$ excludes instability including equality. Finite sequences suffice for these estimates by truncation, since $s_k=O(k^{-2})$ makes the pairing operator bounded and the diagonal form has domain $\sum_i(2i+1)x_i^2<\infty$.

## The comparison theorem

A related comparison in [Moussa and Cohen, Eqs. 8–16](https://arxiv.org/pdf/cond-mat/0607832) considers an Einstein maximum for a single second moment and uses band traces in an anisotropic estimate. The one-line limit below has that scalar precedent. Here the optimization retains separate hydrogen and low-frequency constraints. The anisotropic comparison uses every nonzero frequency transfer and reciprocity. It does not require the band coupling matrix at a fixed phonon energy to be positive semidefinite. The positive definiteness used in Step 1 is in frequency indices for each *individual* patch pair.

**Step 1. Reduce to individual patch spectra.** For every fixed energy, the sequence $(1+c^2k^2)^{-1}$, $c=2\pi k_BT/E$, is positive definite on the integers. It is the Fourier transform of $e^{-|u|/c}/(2c)$ at integer frequencies. Extend a vector evenly across index $-1/2$. Half the full Toeplitz quadratic form is the folded form $P$, proving $P(s_{ab})\succeq0$ by integration. Therefore
$$
2\langle x_a,P(s_{ab})x_b\rangle
\le \langle x_a,P(s_{ab})x_a\rangle+\langle x_b,P(s_{ab})x_b\rangle .
$$
Reciprocity gives
$$
\mathcal F(x)\le\sum_a p_a\,x_a^\top[P(s_a)-D(s_a)]x_a, \tag{2}
$$
where $D$ denotes the diagonal matrix. This inequality keeps the full mass penalty of each patch.

**Step 2. Compare nonzero transfers despite mass renormalization.** Suppose $s$ is a scalar phonon sequence and $s_k\le t_k$ for every $k\ge1$. If the scalar form for $t$ is bounded above by $-\epsilon\sum_i(2i+1)x_i^2$ with $0<\epsilon<1$, then the same bound holds for $s$.

To see this take any finite initial section, keeping the exact diagonal $D$. Maximize the generalized Rayleigh quotient of $P(s)$ against $D(s)-\epsilon\,{\rm diag}(2i+1)$. For nonzero coupling the maximizing Perron vector is positive and nonincreasing. Indeed, the iteration by this inverse diagonal times $P(s)$ preserves that cone. Multiplication by $P$ is convolution of the zero-padded, reflected vector with a symmetric decreasing sequence followed by restriction. The difference of convolution values at $i,i+1$ is
$$
\sum_{l\ge0}(s_l-s_{l+1})(x_{i-l}-x_{i+1+l})\ge0
$$
using the reflected extension. The diagonal divisor is positive increasing. Iteration from a positive constant converges in direction by strict positivity. Zero coupling needs no iteration.

On this vector the coefficient of $s_k$, $k\ge1$, in $x^\top(P-D)x$ is
$$
2\sum_{j\ge k}(x_{j-k}-x_j)x_j+\sum_{i+j=k-1}x_i x_j\ \ge0, \tag{3}
$$
using zeros beyond the finite section. The coefficient of $s_0$ vanishes. Replacing $s$ by $t$ thus proves the bound on the maximizing vector, hence on the full section. Passing to the form domain proves Step 2. The same coefficient test applies directly on any nonnegative decreasing trial vector.

**Step 3. Optimize the moment budgets.** For every positive transfer the kernel is increasing concave in $E^2$. Jensen's inequality on the hydrogen component and the support limit for the rest give simultaneous upper bounds
$$
s_k\le t_k=H\frac{W^2}{W^2+(2\pi k_B T k)^2}
 +(L-H)\frac{B^2}{B^2+(2\pi k_B T k)^2}.
\tag{4}
$$
The last maximization uses $W\ge B$. Equality is attainable in the allowed class by placing the two masses at $W,B$. Thus a two-line spectrum arises from optimization over all spectra. It need not resemble the actual spectrum. Dropping the positive semidefinite repulsion, (2)–(4) show that a strict scalar certificate at $T_0$ excludes any transition at or above $T_0$ since each transfer decreases with $T$. Conversely a positive trial form for (4) gives an admissible example with no repulsion and one patch.

Without a decomposition, total mass $\le L$ and unnormalized moment $\int E^2d\mu\le M$ give the one-line bound with mass $L$ and squared energy $M/L$, by Jensen after padding the measure with zeros. At 473 K the checker excludes $(L,M)=(3.35,62200),(4,59800),(4.20,59250)$, with moments in $\mathrm{meV}^2$.

## How much anisotropy could evade the test?

At the target temperature $T_0=473$ K define the directly calculable ratio
$$
r=\sup_{a,\ k\ge1}\frac{s_{a,k}(T_0)}{\bar s_k(T_0)} .
$$
Assume positive average coupling. If only the **mean** spectrum has the stated budgets, (4) still bounds $\bar s_k$. Each patch is now bounded at $T\ge T_0$ by $r t_k(T_0)$. The same scalar certificate applies after multiplying $L,H$ by $r$, leaving $B,W$ fixed. This yields the following bounds on the smallest possible ratio for instability in the allowed class.

| Mean budgets $(L,H,W)$ | Excluded through | Instability possible at |
|---|---:|---:|
| $(4,2.15,130)$ | 1.209 | 1.210 |
| $(4,1.58,154)$ | 1.142 | 1.143 |
| $(4,1.60,154)$ | 1.135 | 1.137 |
| $(3.35,1.60,154)$ | 1.252 | 1.253 |

For the last column, take one active patch of weight $1/r$ with intrapatch measure $r(H\delta_W+(L-H)\delta_B)$. Give the remaining patch zero interaction. This reciprocal model has precisely the specified mean moments and ratio. It realizes the scaled scalar form on the active patch, which has a positive finite trial vector. The construction establishes sharpness over coupling measures. It places no claim on the realizability of such a partition in a particular lattice. The strict positive test also survives sufficiently small mixing with a reciprocal, patch-independent model of the same mean.

## Reproducing the certificates

[verify.py](verify.py) uses rational arithmetic to decide each inequality. It bounds $B$ by 82.71 and 82.72 meV and $2\pi k_B$ by 0.54144 and 0.54145 meV/K. The script verifies these roundings from the SI constants and $3.14159<\pi<3.14160$. Upper tests increase all nonzero transfers, lower tests decrease them. Step 2 and (3) justify these directions. Floating-point power iteration only proposes a vector.

For an upper certificate the checker verifies $u_0\ge\cdots\ge u_N>0$ and extends $u_i=u_N$ for $i\ge N$, with $N=20$. For $K=128$, each line of mass $c$ at energy $E$ contributes at most $cE^2/[(2\pi k_BT)^2 K]$ to $\sum_{k>K}t_k$. Use that tail estimate in
$$
(P(t)u)_i = u_N\left(t_0+2\sum_{k\ge1}t_k\right)
+\sum_{j<N}P(t)_{ij}(u_j-u_N).
$$
The resulting upper bound is checked strictly below $D_i(t)u_i$ at each index $0\le i\le N$. Beyond $N$ the exact numerator is nonincreasing by convolution and the denominator increases. The maximum verified ratio $q$ is therefore below one on the full half-line. Since $P$ is symmetric with nonnegative entries, applying $2x_ix_j\le x_i^2u_j/u_i+x_j^2u_i/u_j$ termwise gives $x^\top P x\le q x^\top D x$. This proves the gap needed in Step 2 with $\epsilon=1-q$. The auxiliary sequence $u$ need not be square summable. Lower certificates use the first 20 components with a zero tail and the exact finite trial form, so there is no omitted pairing term for that vector.

## What remains unresolved

This analysis isolates a mechanism that is insufficient under explicitly testable budgets. The original [pressure series](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.123.097001) and the [binary decomposition](https://arxiv.org/pdf/1906.02695) do not give the patch measures at 250 GPa. To distinguish Li-induced redistribution of electronic weight from altered hydrogen matrix elements or spectral hardening, one needs the patch-resolved finite-transfer sums and the hydrogen moments from the same calculation, ideally with the two H sites separated by an explicit projection convention. A large $r$ is a necessary escape under the mean budgets, never by itself a sufficient diagnostic of the microscopic cause. The result is also specific to the linearized harmonic model. The [superionic phase calculation](https://arxiv.org/abs/2305.04875) addresses different nuclear dynamics.
