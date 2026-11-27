# A duality between two scales of Čech complexes of hypercube graphs

Yitzchak Shmalo, Einstein Institute of Mathematics, The Hebrew University of Jerusalem.

Let N(Q_n, r) be the Čech complex of the hypercube graph Q_n at integer scale r. We prove that for m >= 3 the reduced homology of N(Q_m, 2m-3) in degree q is isomorphic to the reduced cohomology of N(Q_(m-1), 2m-6) in degree 2^m - q - 4. Combined with known free summands at odd scales, this gives nonzero homology of N(Q_n, 2k) in degree 2^k - 2 for every k >= 4 and n >= k + 2, a degree outside the set proposed by Adams, Shukla and Singh for even scales. We also determine N(Q_4, 4) up to homotopy and the integral homology of N(Q_5, 7), and we show that N(Q_n, 3) is homotopy equivalent to a wedge of three- and four-dimensional spheres for every n >= 3, with explicit multiplicities.

## Contents

- `paper/main.tex`, `paper/main.pdf`: the paper.
- `check_q44.py` gives the computer certificate in the proof of Proposition 1.3 (N(Q_4, 4) is homotopy equivalent to a wedge of S^4 and ten copies of S^6): an acyclic matching on the 19,828 nonempty faces with critical cells in dimensions 0, 4 and 6 (one, one and ten of them), and an integral determinant -1 for the ten eight-vertex boundary-sphere cycles. Output: `q44_output.txt`.
- `euler_scale_three.py` enumerates the faces of N(Q_n, 3) for n = 3, 4, 5, 6 and compares the reduced Euler characteristic with beta_4 - beta_3 from Theorem 1.5 (the final remark). Output: `euler_output.txt`.
- `disjoint_pairs_scale_three.py` checks case (a) of Lemma 5.1 for n = 4, 5, 6: for every pair of disjoint nonparallel edges, the common words of their generating sets vary in at most three coordinates (the final remark). Output: `disjoint_output.txt`.
- `SHA256SUMS`: sha256 of each file above.

The scripts use only the Python standard library (Python 3.9 or later):

    python check_q44.py
    python euler_scale_three.py
    python disjoint_pairs_scale_three.py

The code is under the MIT License (`LICENSE`).
