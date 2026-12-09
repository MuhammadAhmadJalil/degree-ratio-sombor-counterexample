# A Counterexample to Wang and Jahanbani's Conjecture on the Degree-Ratio Sombor Index

A tree of order 2,501 has a strictly larger signless Laplacian spectral radius to degree-ratio Sombor index ratio than every spider of the same order. The proof is analytical and requires no numerical spectral calculation.

## Original conjecture

Wen-li Wang and Akbar Jahanbani, *Sharp Bounds for the Degree-Ratio Sombor Index via Spectral Radii*, MATCH Communications in Mathematical and in Computer Chemistry **98**(1), 379–396 (2027), Conjecture 1, p. 395. The paper was available online by December 9, 2026.

- DOI: [10.46793/match.98-1.26326](https://doi.org/10.46793/match.98-1.26326)
- [Journal article](https://match.pmf.kg.ac.rs/issues/m98n1/m98n1_26326.html)
- [PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match98/n1/match98n1_379-396.pdf)

The conjecture predicts that for orders at least seven a balanced spider with an optimal center degree maximizes the ratio $R(T)=q(T)/\operatorname{DRSO}(T)$ over trees of fixed order. The authors report exhaustive computational tests through order ten. The construction below contradicts the proposed upper bound itself, not merely its equality characterization.

## Definitions

For a connected graph $G$, let $q(G)$ be the largest eigenvalue of its signless Laplacian $Q=D+A$. The degree-ratio Sombor index is

$$\operatorname{DRSO}(G)=\sum_{uv\in E(G)}\sqrt{(d_u/d_v)^2+(d_v/d_u)^2}.$$

A spider is a tree with at most one vertex of degree greater than two. Paths are included in our upper bound. A balanced spider has leg lengths differing by at most one.

## Counterexample

Start with one central vertex and join it to 100 new vertices. From each of those vertices, grow three disjoint paths of eight edges each, using fresh vertices throughout. The resulting tree has

$$1+100+100\cdot 3\cdot 8=2501$$

vertices and 2,500 edges. The center has degree 100, the 100 branch vertices have degree four, and every other vertex has degree one or two.

| Endpoint degrees | Edge count |
|---|---:|
| 100, 4 | 100 |
| 4, 2 | 300 |
| 2, 2 | 1,800 |
| 2, 1 | 300 |

## Main result

For the constructed tree $T$ and every spider $S$ of order 2,501,

$$R(T)>\frac{5}{328}>\frac{1}{75}>R(S).$$

The central vertex gives $q(T)\ge100$ by the Rayleigh quotient. Rational estimates on the four edge types give $\operatorname{DRSO}(T)<6560$. For a spider of center degree $k$, the incidence-matrix spectral bound yields $q(S)\le k+2$, while $\operatorname{DRSO}(S)\ge k^2/2+(2500-k)\sqrt2$. A positive quadratic proves the strict separation uniformly in $k$.

The complete proof is in [PROOF.md](PROOF.md). It applies to all spiders, whether balanced or unbalanced, including paths and stars.

## Reproduce

The verification script uses only the Python standard library (Python 3.10 or newer). It validates the explicit edge list in [tree.json](tree.json), the radical bounds by exact rational squaring, and the positive quadratic bound for every admissible center degree. The proof itself does not require the script.

```bash
python verify.py
```

The actual output is in [results.txt](results.txt). To regenerate the labeled tree instead of using the supplied edge list, run `python verify.py --write-tree`.

## Scope

The result disproves the asserted extremal family at order 2,501. It does not identify the global maximizer, establish the smallest counterexample order, or settle the separate asymptotic claim about optimal center degrees. Publication priority is not asserted.

## License

[MIT](LICENSE).
