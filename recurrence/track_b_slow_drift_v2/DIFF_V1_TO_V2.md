# Release #29 · Response to the slow-drift review

18 December 2026 · Track B / Paper 5A · v2

The v1 report found **0 F / 0 SG / 3 LRG / 0 FS** plus eight ES items. The author assessment after the repairs is **0 F / 0 SG / 0 LRG / 0 FS** for the reported findings. All eight ES items are addressed. Independent review of v2 is pending. No external review, filing or release was initiated.

## Line map

All ranges are inclusive, counted from one with blank lines included. Bare v1 and v2 ranges refer to the respective [manuscript source](paper/main.tex). The report column refers to REVIEW_SLOW_DRIFT.md in the read-only audit directory. The [PDF](paper/main.pdf) retains all original theorem and equation numbers.

| Item | Report lines | v1 location | v2 lines and resolution |
|---|---|---|---|
| **LRG-1** | 174–187 | 1136–1206, 1345–1375, 1422–1450, 1649–1759 | [1183–1281](paper/main.tex#L1183-L1281) gives the table, determinants and chart derivatives. [1306–1338](paper/main.tex#L1306-L1338) gives \(m_0'=13\). [1477–1514](paper/main.tex#L1477-L1514) gives \(m_{\rm pr}=84\). [1562–1598](paper/main.tex#L1562-L1598) and [1727–1733](paper/main.tex#L1727-L1733) bound cutoff, density and lift norms. [1874–1915](paper/main.tex#L1874-L1915) gives the coefficient losses \(62+26=88\). [1917–2019](paper/main.tex#L1917-L2019) counts factors for \(m=1000\) in (50). |
| **LRG-2** | 188–202 | 1452–1493 | [1600–1636](paper/main.tex#L1600-L1636) gives (44), one neighborhood for both corners and the integrable \(d^{-1/2}\) bound. [1638–1679](paper/main.tex#L1638-L1679) proves positivity under dilation, including the circle. [1681–1693](paper/main.tex#L1681-L1693) gives the uniform rectangle cover. Thus \(q_*=\kappa=1\). The interior analyticity observation remains at [1695–1704](paper/main.tex#L1695-L1704). |
| **LRG-3** | 203–214 | 516–542 | [537–553](paper/main.tex#L537-L553) gives the angular source bound. [555–574](paper/main.tex#L555-L574) subtracts the frozen radial profile and integrates the near kernel in three lines. [575–584](paper/main.tex#L575-L584) covers the far field, support radius, center and regularization limit for (17). |
| **ES-1** | 219 | 130–150, 1129–1134 | [154–161](paper/main.tex#L154-L161) follows Theorem 1.2 with the dependence of \(c_1\) on the star and \(e_b\), its smallness for concentrated stars and the limit as \(e_b\uparrow e_0/2\). |
| **ES-2** | 220 | 1250, 1371–1381, 1422–1425, 1749–1759, 1847–1958 | [2431–2481](paper/main.tex#L2431-L2481) collects all exponent dependencies on p. 32. See [1822–1872](paper/main.tex#L1822-L1872) for (49), [2004–2019](paper/main.tex#L2004-L2019) for (50), [2073–2086](paper/main.tex#L2073-L2086) for (42) and [2162–2225](paper/main.tex#L2162-L2225) for (55). |
| **ES-3** | 221 | 170–181 | [181–192](paper/main.tex#L181-L192) integrates the two directions and both radial signs to give \(8\pi^2 wJT\). [193–200](paper/main.tex#L193-L200) credits the imported lemma for conditional uniformity. |
| **ES-4** | 222 | 982–991 | [1024–1038](paper/main.tex#L1024-L1038) separates the spectral assumption from a remark proving the restriction via support of sampled laws and the restricted unitary group. |
| **ES-5** | 223 | §§2–9 | The [notation table](DIFF_V1_TO_V2.md#L25-L34) lists exact source ranges for all six symbol families. |
| **ES-6** | 224 | verify/replay.py 82 | [verify/replay.py 21–37](verify/replay.py#L21-L37) tests the case-insensitive filter against destination warnings, including the parenthesized pdfTeX format. [116–122](verify/replay.py#L116-L122) checks final log and console. |
| **ES-7** | 225 | milestone.json 2–5 | [milestone.json 2–5](milestone.json#L2-L5) marks the proposal unfiled and identifies the historical base. [73–75](milestone.json#L73-L75) records pending review. [HANDOFF.md 32](HANDOFF.md#L32) explains rebasing. [verify/replay.py 100–114](verify/replay.py#L100-L114) checks pending review and nine v2 evidence hashes. |
| **ES-8** | 226 | 335–353, 511–514 | [354–373](paper/main.tex#L354-L373) cites DiPerna–Lions (1989) for the \((2,2)\) argument. [532–535](paper/main.tex#L532-L535) cites Osgood and gives the divergent reciprocal integral. Both references appear at [2496–2504](paper/main.tex#L2496-L2504). |

## ES-5 notation

| v1 symbol | v2 roles and exact source lines |
|---|---|
| \(b\) | Test \(\varphi\) at 241–254, bump \(b(s)\) at 614–627, cutoff exponent \(\lambda_{\rm cut}\) at 1506–1507, block scale \(\upsilon\) at 1822–1831 and 2004–2009. |
| \(L\) | Modulated energy \(\mathcal L\) at 1340–1348, block length \(L_{\rm b}\) at 1814, angular momentum \(L_i\) at 2122–2126 and skew generator \(\mathsf L\) at 2213–2217. |
| \(D\) | Generator \(D\) at 179–180, radial form \(D_2\) in place of its alias at 794–805, squared error \(\mathfrak e\) at 1510–1513 and multiplier \(\mathsf S_j\) at 1980–1988. |
| \(m\) | Mean \(\bar A\) at 383–384, 841–854 and 2184–2193, planar order \(\ell\) at 1324–1333, fixed loss \(m\) at 1876–1881. |
| \(\beta\) | Renormalization \(\Psi\) at 371–373, dipole \(d_\Omega\) at 687–688, exterior exponent \(\beta_{\rm out}\) at 1451–1462, horizons \(\beta,\beta_*\) at 1544–1555 and 2221–2225. |
| \(c\) | Odd profile \(\psi_3\) at 782–784 and 797–802. Explicit rates \(\alpha,r_{\rm clip},r_B,r_P,c_{\rm tr}\) at 2111–2116, 2165–2176 and 2215–2224 replace the changing exponent. |

## Preservation and checks

[verify/continuity.py 11–53](verify/continuity.py#L11-L53) checks the original label order and 66 top-level statement groups against v1 digests. Its 15 local substitutions only undo the name and exponent edits for comparison. Equations inside result statements count with their parent. [verify/replay.py 39–60](verify/replay.py#L39-L60) checks all 62 equation and 16 result numbers in the actual TeX build.

| Repair | Exact checks |
|---|---|
| LRG-1 | [geometry.py 6–67](verify/geometry.py#L6-L67) checks the stratum identities and surface power. [69–117](verify/geometry.py#L69-L117) propagates losses. [exponents.py 15–74](verify/exponents.py#L15-L74) checks the products and block scales. |
| LRG-2 | [strips.py 5–16](verify/strips.py#L5-L16) checks the scaled corners. [18–63](verify/strips.py#L18-L63) checks the radial identity, normalized derivative and shape coordinates. |
| LRG-3 | [kernel.py 5–32](verify/kernel.py#L5-L32) checks both integral bounds and the unsubtracted divergence. |

The replay runs sequentially under [verify/reproduce.sh 1–19](verify/reproduce.sh#L1-L19). The original numerical controls and response experiments are replaced by exact symbolic checks in v2. The independent 72/72 and 50/50 results pertain to v1 only. See [verify/AUDIT.md](verify/AUDIT.md) for the scope of each check.

## Source identity

| Read-only input or deliverable | SHA-256 |
|---|---|
| v1 PACKAGE.sha256 | 4d105485ed57e071c8c917ac4937bf08a7a83def55ce9cf14ffaa998c266caae |
| v1 paper/main.tex | 7853ffc311b63291a47b37cda60e716081f138cbacacada5eb0ce0dd5541a000 |
| v1 paper/main.pdf | 52b2f80fbb48ca1645cccc5aa7b74a569fffe9e56339f30b9794bd3b334e6751 |
| independent_audit_general_k_and_slow_drift_20261218/REVIEW_SLOW_DRIFT.md | 8199ba1462fb8bc7dccba4d480979104b5b69ecf7a7858e2272da0b81f9daebf |
| v2 paper/main.tex | dde346e9333d30fdeae5195df0c4ae02fd62b79ff0366898671c8dc83b153bf6 |
| v2 paper/main.pdf | 64e0cdfff1ad52b0711ff2c706c4a991be2885f512657f460c42674f31afff6b |
