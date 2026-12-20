# A bijection answering Wiseman's question on planted trees and leaf children

**Authors:** Haobo Ma, Wenlin Zhang

Moving each positive even-depth vertex to its grandparent answers Gus Wiseman's question in Open Problems (OEIS Wiki revision 1666467, A007562 item) affirmatively for every positive size with the OEIS singleton convention. The literal planted count at size one is zero. We extend the bijection to all positive shifts of the Euler transform by replacing paths with sets of leaf children.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25436205](https://doi.org/10.5281/zenodo.25436205)
- Concept DOI: [https://doi.org/10.5281/zenodo.25436204](https://doi.org/10.5281/zenodo.25436204)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [oeis-a007562-parity-leaf-child](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a007562-parity-leaf-child?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A bijection answering Wiseman's question on planted trees and leaf children. Mathesis, version 2. https://doi.org/10.5281/zenodo.25436205

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/249a2bca7203560af182ff16b01b1d69b21aad8b/D5/S3/Combinatorics/UnorderedTrees/A007562.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/249a2bca7203560af182ff16b01b1d69b21aad8b/D5/S3/Combinatorics/UnorderedTrees/A007562.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/249a2bca7203560af182ff16b01b1d69b21aad8b/D5/S3/Combinatorics/UnorderedTrees/A007562.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/249a2bca7203560af182ff16b01b1d69b21aad8b/D5/S3/Combinatorics/UnorderedTrees/A007562.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/249a2bca7203560af182ff16b01b1d69b21aad8b/D5/S3/Combinatorics/UnorderedTrees/A007562.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/249a2bca7203560af182ff16b01b1d69b21aad8b/D5/S3/Combinatorics/UnorderedTrees/A007562.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
