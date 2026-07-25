# Glossary

Working definitions. Where a term has a formal definition in the atlas, this entry is the short form and the branch is the authority. Symbols live in [NOTATION.md](NOTATION.md).

## Foundations

- **Scalar** — an element of the field the vector space is built over. In this atlas, a real number unless stated.
- **Field** — a set with addition and multiplication, both associative, commutative and invertible except for division by zero, with distributivity. Scalars must form a field because coordinates need division.
- **Vector** — an element of a vector space. Not a list of numbers; the list is a representation once a basis is chosen.
- **Vector space** — a set with addition and scalar multiplication satisfying the eight axioms.
- **Subspace** — a non-empty subset closed under addition and scalar multiplication. Always contains the zero vector.

## Span, basis and dimension

- **Linear combination** — a finite sum of scaled vectors.
- **Span** — the set of all linear combinations of a set; the smallest subspace containing it.
- **Linear independence** — no vector in the set is a linear combination of the others; equivalently, the only combination equal to zero is the trivial one.
- **Basis** — an independent spanning set. A choice, not a distinguished object.
- **Standard basis** — the columns of the identity. Convenient, not privileged.
- **Dimension** — the number of elements in any basis. Well defined because every basis has the same size, which is a theorem.
- **Coordinates** — the unique scalars expressing a vector in a fixed basis. A description of the vector, not the vector.
- **Change of basis** — the invertible map translating coordinates from one basis to another.

## Maps and matrices

- **Linear map** — a function preserving addition and scalar multiplication. Determined entirely by its action on a basis.
- **Homomorphism** — a structure-preserving map; a linear map is a homomorphism of vector spaces.
- **Isomorphism** — a bijective linear map. Two isomorphic spaces are the same for every purpose linear algebra can see.
- **Kernel** — the preimage of the zero vector. Trivial exactly when the map is injective.
- **Image** — the set of outputs. Its dimension is the rank.
- **Matrix** — the representation of a linear map in a chosen basis. Its columns are the images of the basis vectors.
- **Matrix representation** — `[T]_B`, meaningless without the declared basis `B`.
- **Matrix product** — the representation of a composition of maps. The formula is derived from that, not assumed.
- **Transpose** — the adjoint with respect to the standard inner product. Flipping indices is the computation, not the meaning.
- **Identity** — the map that changes nothing; its matrix is the identity in every basis.
- **Inverse** — the two-sided inverse map, when it exists.
- **Singular matrix** — a square matrix with no inverse; equivalently, one that collapses at least one dimension.
- **Similarity** — `B = P⁻¹AP`: the same map written in another basis. An equivalence relation.

## Elimination and factorization

- **Elementary operation** — a row swap, a row scaling, or adding a multiple of one row to another. Each is an invertible linear map, which is why the solution set survives.
- **Row echelon form** — the staircase form produced by elimination.
- **Reduced row echelon form** — the unique fully reduced form; uniqueness is what lets rank be read off it.
- **Pivot** — the leading non-zero entry of a row in echelon form.
- **Gaussian elimination** — the algorithm that produces echelon form.
- **LU factorization** — what elimination actually produces: a lower and an upper triangular factor.
- **Partial pivoting** — choosing the largest available pivot. Not optional: a small pivot destroys accuracy without ever being zero.

## Structure

- **Rank** — the dimension of the image; the number of directions that survive the map.
- **Nullity** — the dimension of the kernel.
- **Rank-nullity theorem** — rank plus nullity equals the number of columns, always.
- **Column space** — the span of the columns; the set of reachable right-hand sides.
- **Row space** — the span of the rows; the orthogonal complement of the nullspace.
- **Left null space** — the nullspace of the transpose; it names exactly which right-hand sides are impossible.
- **Determinant** — the signed factor by which the map scales volume.
- **Orientation** — what the sign of the determinant records. A reflection flips it.
- **Volume scaling** — the geometric content of the determinant, and its definition in this atlas.

## Geometry

- **Inner product** — a symmetric, bilinear, positive-definite pairing. What adds length and angle to a bare vector space.
- **Dot product** — the standard inner product on `ℝⁿ`.
- **Norm** — a length function: positive, homogeneous, satisfying the triangle inequality.
- **L1** — the sum of absolute values.
- **L2** — the Euclidean norm; the default in this atlas.
- **L-infinity** — the largest absolute component.
- **Frobenius norm** — the L2 norm of a matrix read as a long vector.
- **Cauchy-Schwarz** — the inequality that makes the cosine of an angle legal.
- **Angle** — defined through the inner product and Cauchy-Schwarz.
- **Cosine similarity** — the cosine of the angle; an inner product on normalized vectors and nothing more.
- **Orthogonality** — zero inner product.
- **Orthogonal complement** — everything orthogonal to a given subspace. Itself a subspace.
- **Orthonormal basis** — an orthogonal basis of unit vectors. Coordinates become inner products.
- **Orthogonal matrix** — one whose columns are orthonormal; an isometry, so it does not amplify error.
- **Gram-Schmidt** — the constructive orthonormalization. The classical and modified variants differ measurably in the orthogonality they preserve.
- **QR factorization** — an orthogonal factor and an upper triangular one.
- **Householder reflection** — a reflection used to build QR stably.

## Approximation

- **Projection** — the map onto a subspace along a complement.
- **Projection matrix** — idempotent and symmetric for orthogonal projection.
- **Least squares** — the orthogonal projection of the target onto the column space, written as an algorithm.
- **Normal equations** — `AᵀAx = Aᵀb`. A correct characterization and the worst way to compute it: it squares the condition number.
- **Residual** — what is left over. Orthogonal to the column space at the least-squares solution. A small residual proves backward stability, not accuracy.

## Spectra

- **Eigenvalue** — the scale factor along a direction the map leaves invariant.
- **Eigenvector** — a non-zero vector whose direction the map preserves.
- **Eigenspace** — all eigenvectors for one eigenvalue, together with zero.
- **Characteristic polynomial** — the theoretical route to eigenvalues. Never the numerical one: root-finding is ill-conditioned.
- **Algebraic multiplicity** — the multiplicity of an eigenvalue as a root.
- **Geometric multiplicity** — the dimension of its eigenspace. Always at most the algebraic multiplicity.
- **Diagonalization** — writing a map as a diagonal matrix in an eigenbasis.
- **Defective matrix** — one without enough independent eigenvectors to diagonalize. Not exotic.
- **Symmetric matrix** — equal to its transpose. Real eigenvalues, orthonormal eigenbasis, always diagonalizable.
- **Spectral theorem** — every real symmetric matrix is orthogonally diagonalizable.
- **Quadratic form** — `xᵀAx`. Geometrically an ellipsoid whose principal axes are the eigenvectors.
- **Positive definite** — a quadratic form positive on every non-zero vector; equivalently, all eigenvalues positive.
- **Cholesky** — the factorization that exists exactly for positive definite matrices; its failure is the cheapest reliable definiteness test.
- **Rayleigh quotient** — the variational characterization of eigenvalues.
- **Singular value** — the axis length of the ellipsoid the unit sphere becomes. Non-negative, ordered.
- **SVD** — `A = UΣVᵀ`: a rotation, an axis-aligned scaling, and another rotation. Exists for every matrix.
- **Pseudoinverse** — built from the SVD; gives the minimum-norm least-squares solution.
- **Truncated SVD** — keeping the largest `k` singular values.
- **Eckart-Young** — the theorem that the truncated SVD is the best rank-`k` approximation, with the error equal to the next singular value.
- **Low-rank approximation** — replacing a matrix by one of smaller rank, with a known and predictable error.
- **PCA** — a truncated SVD of centered data. The centering is the difference that matters.
- **Explained variance** — the fraction of total variance captured by the retained components.

## Numerics

- **Machine epsilon** — `2⁻⁵²` in binary64 in this atlas's convention. See [NUMERICAL-POLICY.md](NUMERICAL-POLICY.md).
- **Condition number** — how much the answer moves when the input moves. `κ₂(A) = σ_max / σ_min`. A property of the problem.
- **Forward error** — how wrong the computed answer is.
- **Backward error** — how far the problem you actually solved is from the one you asked about.
- **Stability** — a property of the algorithm: how much error it adds beyond what conditioning forces.
- **Catastrophic cancellation** — subtracting nearly equal quantities and losing significant digits.
- **Tolerance** — a declared bound, derived from epsilon and conditioning, always accompanied by a norm and a justification. Never widened to make a test pass.
- **Numerical rank** — the count of singular values above a declared threshold. A modelling decision, not a fact.
- **Sparse matrix** — one with enough zeros that storing them is wasteful.
- **Iterative method** — one that improves an approximation instead of factorizing.
- **Krylov subspace** — the span of repeated matrix-vector products; the basis of modern iterative methods.

## High dimension and embeddings

- **Concentration of measure** — the phenomenon where a random quantity in high dimension is almost always close to its mean.
- **Curse of dimensionality** — three distinct, separately measurable phenomena: near-orthogonality, volume concentration, and distance concentration.
- **Johnson-Lindenstrauss** — the lemma bounding the dimension into which points can be projected while preserving pairwise distances within a stated distortion.
- **Random projection** — the construction that realizes it.
- **Embedding** — a point in a vector space. Geometry only; how it got there belongs to the AI Atlas.
- **Semantic similarity** — a score computed from embedding geometry. The geometry measures the structure; the training put it there.
- **Recall@k** — the fraction of the true top `k` an approximate index returns. A speedup reported without it is not a result.
