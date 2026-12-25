"""Steady-state planar diffusion illustration using dimensionless inputs."""
from math import isfinite, sqrt


def compare(thickness, resistance, demand=1.0, diffusivity=1.0):
    if not all(isfinite(v) and v > 0 for v in (thickness, demand, diffusivity)):
        raise ValueError("Use positive finite ratios")
    if resistance < 0 or not isfinite(resistance):
        raise ValueError("Use nonnegative finite resistance")
    return (1 / thickness, demand * thickness**2 / diffusivity,
            2 * demand * resistance * thickness, thickness**2 / diffusivity)


def wilson(k, n, z=1.96):
    if not 0 <= k <= n or n <= 0:
        raise ValueError("Invalid counts")
    p = k / n
    center = (p + z*z/(2*n)) / (1 + z*z/n)
    half = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)
    return center - half, center + half


if __name__ == "__main__":
    print("h    r    area  internal  external  total  time")
    for h in (0.5, 1, 2):
        for r in (0, 0.5, 2):
            a, i, e, t = compare(h, r)
            print(f"{h:<4} {r:<4} {a:<5g} {i:<9g} {e:<9g} {i+e:<6g} {t:g}")
    print("10/12 Wilson 95% interval:", wilson(10, 12))
