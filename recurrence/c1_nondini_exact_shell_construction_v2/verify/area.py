"""A rational travelling graph with an exact time-dependent generating function."""
from fractions import Fraction as F
import sys

fault = sys.argv[1:] or ['ok']
if len(fault) != 1 or fault[0] not in {'ok', 'time', 'angle', 'slope', 'jacobian'}:
    raise ValueError('unknown area switch')
fault = fault[0]
# G=a J^2 sin(psi-n t). In the new chart H0(J)=-J^2/2.
for sine, cosine in [(F(3, 5), F(4, 5)), (F(5, 13), F(-12, 13))]:
    a, j, n = F(1, 8), F(7, 5), F(3)
    u = a*j*j*cosine
    d = 1+2*a*j*cosine
    # J = J(psi,I,t), H_old = -J^2/2 + n (I-J).
    jp = a*j*j*sine/d
    ji = 1/d
    jt = -n*jp
    psi_dot = n-(j+n)*ji
    i_dot = (j+n)*jp
    j_dot = jt+jp*psi_dot+ji*i_dot
    theta_dot = psi_dot+(1 if fault == 'angle' else 2)*a*(j_dot*sine+j*cosine*(psi_dot-n))
    if j_dot or theta_dot != -j:
        raise ValueError('canonical speed')
    if -j*j/2+n*u + (1 if fault == 'time' else -1)*n*u != -j*j/2:
        raise ValueError('Hamiltonian shift')
    total = (-(j+n)*jp + (0 if fault == 'slope' else -psi_dot*a*j*j*sine))
    if n*a*j*j*sine+total != 0:
        raise ValueError('graph derivative')
    # Integrate a model test along a signed layer strip in both coordinates.
    # For weight d s the action interval length is just u, regardless of dE/dI.
    old = (j+u)**3/3-j**3/3
    model = (j*j*u+j*u*u+u**3/3)*(-1/j if fault == 'jacobian' else 1)
    if old != model:
        raise ValueError('strip measure')
print('PASS area: canonical velocity, energy shift, graph flux and strip')
