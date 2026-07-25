# Sources

## Policy

- **Primary source first.** A textbook, a standard, a paper, or official documentation. Never a survey when the original is available.
- **Record edition, version and date.** A chapter number without an edition is not a citation.
- **Distinguish four kinds of claim**: a definition, a theorem, a notational convention, and a heuristic or intuition. They are cited differently and are never presented as the same kind of thing.
- **Never present a convention as a mathematical fact.** Row versus column vectors, the order of composition, and linearity in the first versus the second argument of an inner product are conventions. [NOTATION.md](NOTATION.md) declares which one this atlas uses and where that diverges from a source.
- **Declare field and dimension dependence.** State when a result needs `ℂ`, when it needs finite dimension, and when it needs symmetry or definiteness.
- **When two sources use incompatible notation**, document both and choose one explicitly.
- **Not acceptable as a source for a theorem, definition or proof:** SEO blogs, forum answers, lecture summaries of lecture summaries, or the output of a language model.
- **Simplified examples are marked as simplified**, with the simplification named.

## Linear algebra

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, Springer, 2024. Open access. **Principal reference for the abstract, determinant-free development**: vector spaces, independence and dimension, operators, eigenvalues, inner product spaces, the spectral theorem.
- Gilbert Strang, *Introduction to Linear Algebra*, 6th edition, Wellesley-Cambridge Press, 2023, together with MIT OpenCourseWare 18.06. **Principal reference for geometric intuition and the four fundamental subspaces**, which is Strang's signature contribution.
- Paul R. Halmos, *Finite-Dimensional Vector Spaces*, 2nd edition, Springer, 1974. Used for the axiomatic development and for its examples of non-obvious spaces.
- Stephen Boyd and Lieven Vandenberghe, *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*, Cambridge University Press, 2018. Free PDF. Used for the applied reading of least squares, similarity and low-rank structure.
- Kenneth Hoffman and Ray Kunze, *Linear Algebra*, 2nd edition, Prentice-Hall, 1971. Used for additional rigour on fields, canonical forms and the explicit change-of-basis formalism.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis*, 2nd edition, Cambridge University Press, 2012. Used for definiteness criteria, quadratic forms and matrix-analytic statements.

## Numerical linear algebra

- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, SIAM, 1997. **Central reference for the always-active branch**: norms, conditioning, stability, QR, least squares, the SVD, eigenvalue algorithms, iterative methods.
- Gene H. Golub and Charles F. Van Loan, *Matrix Computations*, 4th edition, Johns Hopkins University Press, 2013. Reference for algorithmic organization, cost, and the practical form of every factorization.
- Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd edition, SIAM, 2002. **The source for every stability claim in this atlas**, cited by chapter. Where a stability result is used without proof, this is the citation.
- LAPACK Users' Guide, 3rd edition, SIAM, 1999, plus current LAPACK and BLAS reference documentation. Used as the differential-verification oracle and as a case study of real implementation, always declared as such.
- IEEE Standard 754-2019 for Floating-Point Arithmetic. The arithmetic model. Bit layout belongs to Low-Level Atlas I.
- David Goldberg, "What Every Computer Scientist Should Know About Floating-Point Arithmetic", *ACM Computing Surveys* 23(1), 1991. The engineering reading of floating-point error.

## Proof and foundations

- Daniel J. Velleman, *How to Prove It: A Structured Approach*, 3rd edition, Cambridge University Press, 2019. Principal reference for proof strategy.
- Richard Hammack, *Book of Proof*, 3rd edition, 2018. Freely available. Principal reference for notation, quantifiers and worked technique examples.
- Lean 4 documentation and the mathlib4 library documentation. Reference for the formalized fragment at Spectra v16. Documentation only; never the source of a mathematical statement.

## High-dimensional geometry

- Avrim Blum, John Hopcroft and Ravindran Kannan, *Foundations of Data Science*, Cambridge University Press, 2020. Free PDF. **Principal reference for high-dimensional geometry with self-contained proofs**, chapter 2.
- William B. Johnson and Joram Lindenstrauss, "Extensions of Lipschitz mappings into a Hilbert space", *Contemporary Mathematics* 26, 1984. The original lemma.
- Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science*, Cambridge University Press, 2018. Awareness-level only. Most of this belongs to Mathematics Atlas III and is marked as such wherever it is touched.

## Applications

- Carl Eckart and Gale Young, "The approximation of one matrix by another of lower rank", *Psychometrika* 1(3), 1936. The original low-rank approximation result.
- Karl Pearson, "On lines and planes of closest fit to systems of points in space", *Philosophical Magazine* 2(11), 1901, and Harold Hotelling, "Analysis of a complex of statistical variables into principal components", *Journal of Educational Psychology* 24, 1933. The two origins of principal component analysis.
- NumPy and SciPy reference documentation, with version recorded at use. Reference implementation and oracle only.
- Approximate nearest neighbour literature, cited per claim where a specific structure or measurement is used. Application context only; no statement about the geometry rests on it.

## Complementary intuition, never a source of record

- Grant Sanderson (3Blue1Brown), *Essence of Linear Algebra*. May be cited **exclusively** as complementary visual intuition and always marked as such. Never the source of a statement, a definition or a proof. This atlas does not reproduce its framing or its sequence.

## Cross-atlas references

Other atlases are referenced by full external URL, never by wikilink.

- Low-Level Atlas I, <https://ldamoredev.github.io/lowlevel-notes> — IEEE 754 representation, memory layout.
- AI Atlas, <https://ldamoredev.github.io/ai-notes> — how embedding models are trained and evaluated.
- Payments & Financial Systems Atlas, <https://ldamoredev.github.io/payments-financial-systems-notes> — exact decimal money, the deliberate opposite of this atlas's relationship to floating point.
- WebAssembly AI Atlas, <https://ldamoredev.github.io/wasm-ai-notes> — compilation and scheduling of numeric kernels.
