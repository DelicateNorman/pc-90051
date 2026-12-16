# Why the auxetic benchmark resists a cell bracket

On the external **auxetic** instance, no simple cubic unit cell, for **any partition** into these two phases, can give a positive gap after any $j=1,\ldots,6$ via the task's modified-free / Dirichlet cell bracket. The same holds after rotation and uniform scaling. This is an obstruction to that sufficient proof method, not a claim that physical Bloch gaps cannot exist.

## The two spectra

Normalize as in the task. The two densities are $1,5/2$, the shear moduli $1,7/3$, the bulk moduli $1/6,7/9$. For a constant $0<s\le1$ let $N_j(s)$ be the unrestricted eigenvalues of the modified form
$$
 b_s(u)=\int s|\nabla u|^2+(\lambda+s)|\mathrm{div}\,u|^2+
              2(\mu-s)|\mathrm{sym}\nabla u|^2
$$
in the density inner product. Denote physical zero-trace eigenvalues by $D_j$. These are squared angular frequencies. On zero-trace fields $b_1$ equals the physical energy by integration by parts. Since $\lambda+1>0$ in each phase, $b_1\ge\int|\nabla u|^2$. The scalar Dirichlet cube eigenvalues start at $3\pi^2$, then $6\pi^2$, and occur three times in the uncoupled vector comparison. Hence
$$
 D_1\ge6\pi^2/5,\qquad D_4\ge12\pi^2/5 .
$$
A bracket after $j$ requires $D_j<N_{j+1}(s)$. The three translations give $N_1=N_2=N_3=0$.

## A fourth trial direction

Use coordinates centered at the origin. Supplement the translations by $u=(h(y),-h(x),0)$ with $h(t)=t-t^3/2$. This field is unweighted mean zero. Adding a translation does not change its energy and cannot decrease its mass below $\int|u|^2$. Put $m=\int h^2$, $p=\int(h')^2$, $q=\int h'$, with one-dimensional integrals over $[-1/2,1/2]$. Then $\mathrm{div}\,u=0$, $\int|\nabla u|^2=2p$ and $2\int|\mathrm{sym}\nabla u|^2=2(p-q^2)$. Therefore
$$
 N_4(s)\le\frac{s p+(7/3-s)(p-q^2)}m
 \le\frac{p+(4/3)(p-q^2)}m=\frac{21364}{1919}<6\pi^2/5.
$$
Indeed $m=1/12-1/80+1/1792$, $p=1-1/4+9/320$ and $q=7/8$. This excludes $j=3$ as well as the trivial first two cases.

\newpage

## A seven-dimensional space with a choice of strain

Let $f$ be the B volume fraction, $c$ the density centroid in the centered unit cube, and $C=\int\rho(z-c)(z-c)^\top dz$. Use principal axes of $C$ in decreasing eigenvalue order. Add to translations the fields
$$
 u=(W+tH)(z-c),\qquad W^\top=-W,\quad
 H=I/\sqrt3\quad\text{or}\quad H=\mathrm{diag}(1,-1,0)/\sqrt2 .
$$
Choose just one $H$ below. The four added directions have zero weighted mean. Skew and diagonal parts are orthogonal in energy and mass, the latter because $HC$ is diagonal. Complexification gives the same bounds. The skew part costs $s|W|_F^2$ and has mass at least $|W|_F^2/12$ since $C\ge I/12$. For the two unit strains the energy coefficients are respectively
$$
 2s+3\overline K,\qquad 2\overline\mu-s .
$$
Indeed the first is $s+3(\overline\lambda+s)+2(\overline\mu-s)$, including the full gradient term omitted in the initial version. Take the cheaper strain. Its coefficient is at most the weighted mean with weights $1/3,2/3$, namely $\overline K+4\overline\mu/3=3/2+43f/18$.

Both strain masses are at least $\mathrm{tr}(C)/3$: the second averages the largest two eigenvalues. Put $R=(3f/(4\pi))^{1/3}$. Moving volume outside the ball about $c$ of radius $R$ into its missing interior only decreases the second moment, so
$$
 \frac{\mathrm{tr}(C)}3 \ge \frac1{12}+\frac12\int_B |z-c|^2 dz
 \ge \frac1{12}+\frac3{10} fR^2\ge\frac1{12}+\frac9{80}f^{5/3}.
$$
The last step uses $\pi<22/7$. The tangent at $f=27/64$ gives $f^{5/3}\ge15f/16-81/512$. Hence
$$
 23\left[\frac1{12}+\frac9{80}\left(\frac{15f}{16}-\frac{81}{512}\right)\right]
 -\left(\frac32+\frac{43f}{18}\right)=\frac{899}{122880}+\frac{85f}{2304}>0.
$$
Thus $N_7(s)<23<12\pi^2/5\le D_4$, excluding the bracket for $4\le j\le6$.

## Equal-density near-incompressible control

For the other unresolved input, $\rho=1$ and $\mu_A=1,\ \mu_B=4497/400$. The same $b_1$ argument gives $D_1\ge3\pi^2$ and $D_4\ge6\pi^2$. Three rotations and translations give $N_6\le12$, ruling out $j\le5$. For $j=6$ add a single symmetric trace-free affine gradient to the skew gradients. Its energy per squared Frobenius norm is $2\overline\mu-s$ and its mass is $1/12$. Thus $N_7\le24(1+4097 f/400)$, excluding also $j=6$ when $f\le 7/50$. This leaves larger fractions at index six open, as well as more general geometries and other certificate methods.
