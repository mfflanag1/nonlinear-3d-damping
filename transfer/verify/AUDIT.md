# Forward VII · Author audit

The proofs are stated at manuscript level. There has been no independent review or formal verification. The computations below test vulnerable steps without certifying the theorem.

## Proof checks

* Work is the derivative of a position test along the unperturbed orbit. Axial torque is its derivative in the azimuthal angle. The mean of torque perpendicular to the normal need not vanish. Orientation converges by ordinary time integration because frequencies do not depend on it.
* In the stationary dual estimate, one frequency derivative costs \(K\) in \(L^2\) for spatial frequencies up to \(K\). The line trace after squaring costs \(K\) by interpolation. The slice Jacobian is at most one. Cauchy–Schwarz across torus modes comes after the line estimate, at fixed temporal frequency.
* For true transport with \(g_s\) a transported signed initial mass, the short-time high-frequency estimate needs only \(F g_s\) in phase \(L^2\). The comparison against the stationary flow uses \(G g_s\), where \(G\) is the error. This distinction avoids treating the full gravitational force as small.
* For \(11/6<p\le2\) take \(K=T^{2p/11}\), \(H=M=K^2\). The five normalized terms have powers \(-p/11,-p/11,-p/11,-7p/11,-p/11\). Pairing with the force error over a time interval of length at most \(T\) gives \(T^{1-12p/11}\). The weighted maximal series has strictly negative dyadic exponent \(2-12p/11\). The method does not include equality. At faster rates one first decreases the exponent to 2.
* To bound a maximum over time, a maximizing time must be allowed to depend on the initial label. At a fixed dyadic size, the label sets for the selected intervals are disjoint, as are the time intervals. The sum of squares estimates survive by domination by the squared transported density. An endpoint estimate alone is insufficient.
* The limiting spatial marginals are identified for time shifts in a bounded interval before concluding interior confinement. The limiting invariants can be measured on any weak cluster point. This avoids a uniform convergence assumption at the surface or near singular action coordinates.
* Integrability of the frequency error gives tracking. The separate estimate for time times the error gives convergence of the pulled back points. Neither implies a smooth or invertible scattering map.

## Numerical diagnostics

| Script | Check and control |
| --- | --- |
| [twist.py](twist.py) | Integrate Cartesian motion in four numerically computed Lane–Emden potentials, locate successive pericenters, and take finite differences in squared turning radii. The determinant of period and azimuth at the smaller scale agrees with the leading formula to relative error below 0.14%. A rank-one variant fails. This is a local test, with no claim of a global sign. |
| [torque.py](torque.py) | Rotate an eccentric orbit and average a nonspherical gradient. Absolute errors in work and axial torque stay below \(10^{-14}\), while the full vector torque has magnitude above 0.74. A field with nonzero curl produces nonzero means. |
| [maximal.py](maximal.py) | Compare a direct labelwise maximum to separated signed dyadic blocks with random centered increments and planted monotone paths. Endpoint-only controls miss the excursions. Fraction arithmetic tests all five powers, including the excluded endpoint. This finite model does not test continuous-time regularity. |

From transfer run `sh verify/reproduce.sh`. This verifies the SHA-256 manifest, reruns all tests with one BLAS thread and compares their logs byte for byte. It builds the manuscript with three TeX passes in a fresh directory, checks the final log and compares extracted text with the shipped PDF. Exact output can vary with numerical and TeX versions on other computers.
