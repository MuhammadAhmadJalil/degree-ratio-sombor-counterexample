# Analytical disproof

## 1. Statement and notation

Let $G$ be a connected simple graph, let $d_v$ be its vertex degrees, and let $q(G)$ be the largest eigenvalue of the signless Laplacian $Q(G)=D(G)+A(G)$. Define

$$\operatorname{DRSO}(G)=\sum_{uv\in E(G)}\sqrt{(d_u/d_v)^2+(d_v/d_u)^2},\qquad R(G)=\frac{q(G)}{\operatorname{DRSO}(G)}.$$

Conjecture 1 in Wang and Jahanbani's paper (p. 395) asserts a path-or-balanced-spider upper bound on $R(T)$ for every tree of order at least three, with balanced spiders predicted to attain the maximum from order seven onward. We refute the bound at order 2,501, even if arbitrary unbalanced spiders are allowed.

**Theorem.** There exists a tree $T$ on 2,501 vertices such that for every spider $S$ on 2,501 vertices (including paths),

$$R(T)>\frac{5}{328}>\frac1{75}>R(S).$$

## 2. A spectral bound

Let $B$ be the unoriented vertex-edge incidence matrix of $G$: its column for edge $uv$ has a one at each endpoint and zeros elsewhere. Then $BB^{\mathsf T}=Q(G)$. The nonzero eigenvalues of $BB^{\mathsf T}$ and $B^{\mathsf T}B$ agree, so their largest eigenvalues agree for a graph with an edge. The latter matrix is nonnegative. Its row indexed by $uv$ has sum $2+(d_u-1)+(d_v-1)=d_u+d_v$. The maximum absolute row-sum norm therefore gives

$$q(G)\le\max_{uv\in E(G)}(d_u+d_v).$$

Also, the Rayleigh quotient evaluated at the coordinate unit vector of any vertex $v$ gives $q(G)\ge d_v$.

## 3. Universal bound for spiders

Let $S$ be a spider on 2,501 vertices, with center degree $k$. If $S$ is a path, choose any internal vertex as center and set $k=2$. In all cases $2\le k\le2500$, and every vertex other than the center has degree at most two. The spectral bound gives $q(S)\le k+2$: center edges have degree sum at most $k+2$ and other edges have degree sum at most four.

For each of the $k$ center edges with other endpoint of degree $d\le2$, the DRSO contribution is at least $k/d\ge k/2$. For any edge the contribution is at least $\sqrt2$, since $x^2+x^{-2}\ge2$ for $x>0$. There are $2500-k$ non-center edges. Consequently

$$\operatorname{DRSO}(S)\ge\frac{k^2}{2}+(2500-k)\sqrt2\ge\frac{k^2}{2}+\frac75(2500-k).$$

The second inequality is non-strict to include the star case, where $2500-k=0$. Subtracting $75(k+2)$ from the last expression gives

$$\begin{aligned}
\frac{k^2}{2}-\frac{382}{5}k+3350
&=\frac12\left(k-\frac{382}{5}\right)^2+\frac{10788}{25}\\
&>0.
\end{aligned}$$

Thus $\operatorname{DRSO}(S)>75(k+2)\ge75q(S)$, and $R(S)<1/75$. This covers all leg lengths and center degrees, including stars and paths.

## 4. Counterexample construction

Construct $T$ with a root $r$ and 100 neighbors $b_1,\ldots,b_{100}$. At each $b_i$, attach three internally disjoint paths of length eight edges, each using eight fresh vertices. No other edges are present. Every new vertex is attached by exactly one edge to a previously constructed vertex. Thus the resulting graph is connected and acyclic, hence a tree. Its order is $1+100+100\cdot3\cdot8=2501$ and its size is 2,500.

The root has degree 100; the vertices $b_i$ have degree four. Each attached path contains seven new degree-two vertices followed by a degree-one vertex. The degree multiset is therefore one degree 100, 100 degree four, 2,100 degree two and 300 degree one. The 300 attached paths each contribute one edge of type (4,2), six of type (2,2), and one of type (2,1). Together with the 100 root edges, this yields the following exact index:

$$\begin{aligned}
\operatorname{DRSO}(T)
&=100\sqrt{625+1/625}+600\sqrt{4+1/4}+1800\sqrt2.
\end{aligned}$$

Use the strict rational bounds

$$\sqrt{625+1/625}<26,\qquad \sqrt{4+1/4}<21/10,\qquad \sqrt2<3/2.$$

Each follows by squaring positive quantities. Hence

$$\operatorname{DRSO}(T)<100\cdot26+600\cdot\frac{21}{10}+1800\cdot\frac32=6560.$$

The root-coordinate Rayleigh quotient gives $q(T)\ge100$. Since the index is positive,

$$R(T)>\frac{100}{6560}=\frac5{328}>\frac1{75},$$

where the final inequality follows from $5\cdot75=375>328$.

## 5. Conclusion

Combining Sections 3 and 4 proves the theorem. In particular, the constructed tree beats every path or balanced spider of order 2,501, directly contradicting the conjectured upper bound. This is a fully analytical disproof; decimal approximations and finite enumeration of spiders are not needed. QED.

## 6. Verification and limitations

`verify.py` checks the explicit graph, all rational estimates, and the quadratic identity with Python's `Fraction` type. It also independently checks the rational spider bound for each integer center degree from 2 through 2,500, without enumerating leg lengths. This is a consistency check of the analytical proof, not a replacement for it.

No claim is made that this tree maximizes the ratio or is a smallest counterexample. The conjecture's additional asymptotic claim about the optimal spider center degree is not addressed. Publication priority is unconfirmed.

## Reference

Wen-li Wang and Akbar Jahanbani, *Sharp Bounds for the Degree-Ratio Sombor Index via Spectral Radii*, MATCH Commun. Math. Comput. Chem. **98**(1), 379–396 (2027), Conjecture 1, p. 395. DOI: [10.46793/match.98-1.26326](https://doi.org/10.46793/match.98-1.26326). [Journal page](https://match.pmf.kg.ac.rs/issues/m98n1/m98n1_26326.html).
