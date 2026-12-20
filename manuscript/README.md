# A bijection answering Wiseman's question on planted trees and leaf children

Run tectonic note.tex with Tectonic 0.17.0 or pdflatex note.tex twice with Latin Modern and xurl. The bibliography is included. The note is licensed under CC BY 4.0.

Run python3 check_trees.py with Python 3.9 or later to reproduce finite-check.txt. The program generates all unordered rooted shapes through size 12 by taking multisets of smaller shapes with total size one less. It checks the two parent maps and marker choices, the root-path construction for every shift up to the size, and local coprimality by prime supports represented by child types. Reference coefficients are from [A007562](https://oeis.org/A007562/b007562.txt) and [A007560](https://oeis.org/A007560/internal). The final line counts words of the first-return recursion in Section 3.

The [Lean source](https://github.com/the-omega-institute/trureturing/blob/249a2bca7203560af182ff16b01b1d69b21aad8b/D5/S3/Combinatorics/UnorderedTrees/A007562.lean) gives the equivalence at shift two in classEquiv and the literal and normalized counts in result. The note gives written proofs of the general theorem and corollaries.
