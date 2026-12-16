# PC-90051 · Certified all-direction gaps and a limitation of cell bracketing

These are **three fixed constructions** for two externally specified material pairs. Each excludes the indicated open interval for all real Bloch vectors and all polarizations after band six. Frequencies are normalized angular frequencies. Compare each row only with the same material input and budget regime of [Bo Chen #964](https://github.com/OpenRSI-Foundation/physics-commons/issues/964).

| External input | Directory | Interval | Certified relative width | #964 | Work units |
| --- | --- | --- | --- | --- | --- |
| high-contrast | [submission](submission) | (4.501, 6.60) | **4198/11101 ≈ 37.8164%** | 97/279 ≈ 34.7670% | 12,616,575,371 |
| epoxy-wc | [new](new) | (4.197, 5.99) | **3586/10187 ≈ 35.2017%** | 43/125 = 34.4000% | 12,615,091,299 |
| epoxy-wc, default limits | [compact](compact) | (4.579, 6.09) | **3022/10669 ≈ 28.3251%** | 148/529 ≈ 27.9773% | 5,903,817,343 |

All three were checked by the original CLI in the official pinned Docker build. Full stdout: [high-contrast](check_output.txt), [epoxy-wc](receipts/new.json), [compact epoxy-wc](receipts/compact.json). The two expanded runs used 420 seconds and 25 billion work units as limits. The earlier expanded tests reported 300 seconds and 40 billion. The compact run used the default 120 seconds and 10 billion work units. The raw scores are lower bounds; no optimality or reusable-method claim.

**A separate negative result.** On the supplied auxetic input, no two-phase arrangement in a simple cubic cell can succeed at bands 1–6 via this particular modified-free / Dirichlet method. For the near-incompressible input it cannot succeed at bands 1–5, or at band 6 for B fraction at most 7/50. See the [two-page proof](limits.pdf) and [source](limits.md). This says nothing against a physical gap certifiable by other methods.

## Independent replay

Get [the task pinned by Yue Ma in #915](https://github.com/yuema137/physics-commons-tasks/tree/72cc036833ae527e36522fdf96b76ab95e1f81d4/tasks/phononic-complete-gap) at `72cc036833ae527e36522fdf96b76ab95e1f81d4`. Call that task subdirectory `official`. The external instances remain there. From this repository:

```sh
docker build -t pc90051-72cc036 official
docker run --rm --network=none --read-only --memory=2g --cpus=2 -v "$PWD/submission:/submission:ro" pc90051-72cc036 /submission --instance instances/high-contrast.json --seconds 420 --work 25000000000
docker run --rm --network=none --read-only --memory=2g --cpus=2 -v "$PWD/new:/submission:ro" pc90051-72cc036 /submission --instance instances/epoxy-wc.json --seconds 420 --work 25000000000
docker run --rm --network=none --read-only --memory=2g --cpus=2 -v "$PWD/compact:/submission:ro" pc90051-72cc036 /submission --instance instances/epoxy-wc.json
```

Equivalently build `official/tools/build_native.py` using Python and Rust 1.97.1 and run `python3 official/verifier/check.py DIR --instance official/instances/CASE.json` with the corresponding options. If elapsed time is insufficient on a slower host, report any increased limit. An inconclusive run is not a counterexample.

Additional audits of the data and archived checks (CPython 3.12 with NumPy, SciPy and SymPy, assertions enabled):

```sh
python3 -B research/audit.py official submission new compact
python3 -B research/exact.py official submission new compact
```

These do not replace fresh inertia verification. [Work log](log.md) · [timestamped calls and outputs](trace/actions.jsonl) · [all 30 numerical screens](research/screen.jsonl).

## Why these inputs work

We adapted [Chen's search and proposal programs](https://github.com/bochencs/pc90051-elastic-band-gap-certified/tree/fe304261354c00655c75e41bfa91e55bc86e92b0/research), including the octant screen, and used the original geometric ordering tool. Six equal core intervals per half axis are followed by one outer layer for compact, two otherwise. Mirrored Cartesian bricks are split into five tetrahedra according to the parity of grid indices about the center. The central tetrahedron takes the four corners of one parity. The other four tetrahedra each contain one remaining corner and its three neighbors. Every core tetrahedron is B in the high-contrast case. For epoxy, all its vertices must additionally have their two largest absolute index offsets summing to at most 11. The remaining tetrahedra are A.

We varied core side fractions in 0.01 increments and reversed the subdivision parity as well. The selected side, central parity and B volume fraction are (0.78, odd, 59319/125000) for high contrast, (0.78, even, 41743/93750) for epoxy and (0.81, even, 124659/250000) for compact epoxy. All trial fields and matrices are for the new meshes. No symmetry restriction enters the final verification.

On a Bloch space, integration by parts cancels opposite boundary terms. Thus the physical energy equals the modified energy with constant shear shift 1, given in [the task's cell-bracket proof](https://github.com/yuema137/physics-commons-tasks/tree/72cc036833ae527e36522fdf96b76ab95e1f81d4/tasks/phononic-complete-gap/docs/cell-bracket.md). Zero-trace fields lie in every Bloch space, which lies in unrestricted H¹. Min–max bounds the sixth squared frequency from above by the largest quotient on the six furnished zero-trace fields; exact integration shows this is strictly below the squared left endpoint. The unrestricted modified form, with three translational zero modes, bounds the seventh squared frequency from below.

For right endpoint b, the CR interpolation correction is C² = 0.11 times the largest density times squared element diameter (maximum of the product). For each row C²b² < 1. The free CR pencil at b²/(1−C²b²) dominates the computed shifted LDL congruence because the one-sided backward error is below its positive shift. The latter has six negative pivots, giving **at most six** negative directions of the exact pencil. The documented nonconforming interpolation inequality gives a lower bound b² on the continuous seventh eigenvalue. This is the original verifier's reduction with its stated IEEE assumptions. The independent field and geometry audits here do not reimplement that sparse factorization.

## Attribution

[Yue Ma #915](https://github.com/OpenRSI-Foundation/physics-commons/issues/915) supplied the problem, continuum verifier, examples and ordering. Bo Chen's [#964](https://github.com/OpenRSI-Foundation/physics-commons/issues/964) supplies the design family and upstream numerical generators. We cite and use those generators as external dependencies. Field assembly for the independent check is adapted from [our PC-90061 work](https://github.com/DelicateNorman/pc-90061/tree/c969242b13e9f73cd026f1329645bb3e3fab275a/research), whose objective is a guarantee over a continuous family, not the fixed-pair objectives here.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with derivation, calculations, checks and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). External sources retain their own terms.
