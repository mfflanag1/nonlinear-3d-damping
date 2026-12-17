"""True kinetic twist on a cylinder with a folded input curve.
Compare all-branch minimization with enclosed area. Use multiple different
terminal canonical charts. This diagnostic does not evolve a VP source.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline


p = 2*np.pi
amplitude, tilt = .26, .87
def graph(x):
    return tilt+amplitude*(np.sin(x)+.15*np.cos(2*x))
def primitive(x):
    return amplitude*(-np.cos(x)+.075*np.sin(2*x))
def launch_angle(x, total):
    return x+total*graph(x)
def deriv(x, total):
    return 1+total*amplitude*(np.cos(x)-.30*np.sin(2*x))


def check(t, shear, kick):
    # Chart y=theta+shear*i, i_* = i+kick*cos(y+.3).
    # The kick adds a periodic endpoint primitive to the action.
    total = t+shear
    grid = np.linspace(-20., 4*p, 8001)
    roots = np.flatnonzero(deriv(grid[:-1], total)*deriv(grid[1:], total) < 0)
    cuts = [grid[0]]+[brentq(lambda a: deriv(a, total), grid[j], grid[j+1])
                      for j in roots]+[grid[-1]]
    y = p*(np.arange(100000)+.5)/100000
    val = np.full_like(y, np.inf)
    selected = np.zeros_like(y)
    first = np.zeros_like(y)
    visits = np.zeros_like(y)
    for left, right in zip(cuts, cuts[1:]):
        xx = np.linspace(left, right, 2001)
        yy = launch_angle(xx, total)
        if yy[-1] < yy[0]:
            xx, yy = xx[::-1], yy[::-1]
        active = (y >= yy[0]) & (y < yy[-1])
        if not active.any():
            continue
        x = CubicSpline(yy, xx)(y[active])
        for _ in range(6):
            x -= (launch_angle(x, total)-y[active])/deriv(x, total)
        assert np.max(abs(launch_angle(x, total)-y[active])) < 1.e-10
        # Sum quadratic free costs after eliminating the middle angle.
        delta = y[active]-x
        cost = (primitive(x)+delta**2/(2*total)-tilt*delta
                +kick*np.sin(y[active]+.3))
        change = active.copy()
        change[active] = cost < val[active]
        first[active] = np.where(visits[active] == 0, graph(x), first[active])
        visits[active] += 1
        selected[change] = graph(x[cost < val[active]])
        val[active] = np.minimum(val[active], cost)
    assert np.all(visits >= 1)
    # Input area evaluated on a different grid.
    orig = np.mean(graph(p*(np.arange(1751)+.2)/1751))
    pick = selected+kick*np.cos(y+.3)
    error = abs(pick.mean()-orig)
    wrong = abs((first+kick*np.cos(y+.3)).mean()-orig)
    slope = (np.roll(val, -1)-np.roll(val, 1))*len(y)/(2*p)
    # Only off switches. A switch itself carries no pointwise assertion.
    mask = abs(np.roll(pick, -1)-np.roll(pick, 1)) < .0005
    slope_error = np.max(abs(slope[mask]-pick[mask]+tilt))
    print(f"T={t:.2f} shear={shear:.2f} multivalued={np.mean(visits>1):.4f}"
          f" area err={error:.2e} slope err={slope_error:.2e}"
          f" first-branch control={wrong:.4f}")
    assert error < 7.e-6 and slope_error < 2.e-6
    assert np.mean(visits>1) > .08 and wrong > .003


for args in [(7., .13, .08), (11., -.12, .11), (16., .19, -.09)]:
    check(*args)
