"""Full Newtonian family in Jacobi coordinates, checked in Cartesian coordinates.

The launch is axially symmetric: the two stellar osculating elements are
fixed. Alter the planet's rotating x, dy/df and the time to the next symmetry
line. Bisection in mass is not required. A local secant predictor followed
by Newton correction traces one branch; it cannot rule out other branches.
"""

import math
import numpy as np
from numba import njit
from scipy.integrate import solve_ivp
from orbit import EARTH, REFERENCE, simulation


@njit(cache=True)
def kernel(x, y):
    r2 = x * x + y * y
    k = r2 ** (-1.5)
    return k, k * (1 - 3 * x * x / r2), k * (-3 * x * y / r2), k * (1 - 3 * y * y / r2)


@njit(cache=True)
def rhs(t, z, p, B):
    A = 1 - B
    # R = B-A, q = planet - stellar barycentre. Relative stellar orbit does respond.
    # The derivative of r/r^3 is I/r^3 - 3rr^T/r^5. In the stellar plane the
    # normal variational equations separate. Integrate all 8x8 and 4x4 entries.
    w = np.empty_like(z)
    x, y, h, k = z[0], z[1], z[2], z[3]
    ax, ay = h + B * x, k + B * y
    bx, by = h - A * x, k - A * y
    R = kernel(x, y)
    U = kernel(ax, ay)
    W = kernel(bx, by)
    w[:4] = z[4:8]
    w[4] = -R[0] * x + p * (W[0] * bx - U[0] * ax)
    w[5] = -R[0] * y + p * (W[0] * by - U[0] * ay)
    w[6] = -(1 + p) * (A * U[0] * ax + B * W[0] * bx)
    w[7] = -(1 + p) * (A * U[0] * ay + B * W[0] * by)
    if len(z) == 8:
        return w
    # Transfer position derivatives.
    w[8:40] = z[40:72]
    w[72:80] = z[80:88]
    for m in range(4):
        p11 = -R[m] - p * (A * W[m] + B * U[m])
        p12 = p * (W[m] - U[m])
        p21 = (1 + p) * A * B * (W[m] - U[m])
        p22 = -(1 + p) * (A * U[m] + B * W[m])
        if m == 0:
            for col in range(4):
                w[80 + col] = p11 * z[72 + col] + p12 * z[76 + col]
                w[84 + col] = p21 * z[72 + col] + p22 * z[76 + col]
        else:
            for i in range(2):
                j = m - 1 - i
                if j < 0 or j > 1:
                    continue
                for col in range(8):
                    r1 = z[8 + j * 8 + col]
                    r2 = z[24 + j * 8 + col]
                    if j == 0:
                        w[40 + i * 8 + col] = p11 * r1 + p12 * r2
                        w[56 + i * 8 + col] = p21 * r1 + p22 * r2
                    else:
                        w[40 + i * 8 + col] += p11 * r1 + p12 * r2
                        w[56 + i * 8 + col] += p21 * r1 + p22 * r2
    return w


def shoot(mass, u, tol, binary, half=True, var=True, dense_output=False):
    D, V = binary.d, binary.v
    x, yd, T = u
    v = np.array([D, 0.0, D * x, 0.0, 0.0, V, 0.0, V * (x + yd)])
    z0 = np.r_[v, np.eye(8).ravel(), np.eye(4).ravel()] if var else v
    ret = solve_ivp(
        rhs,
        (0.0, T if half else 2 * T),
        z0,
        args=(mass * EARTH, binary.mu),
        method="DOP853",
        rtol=tol,
        atol=tol * 0.01,
        dense_output=dense_output,
    )
    if not ret.success:
        raise ArithmeticError(ret.message)
    return ret


def evaluate(mass, u, tol, binary):
    D, V = binary.d, binary.v
    ret = shoot(mass, u, tol, binary)
    w = ret.y[:, -1]
    x, y, h, k, xd, yd, hd, kd = w[:8]
    # Time reflection about the binary axis. The two positions must align,
    # and both velocities must be normal to the axis. The axis can precess.
    target = np.array([x * xd + y * yd, x * k - y * h, x * hd + y * kd])
    deriv = np.array(
        [
            [xd, yd, 0, 0, x, y, 0, 0],
            [k, -h, -y, x, 0, 0, 0, 0],
            [hd, kd, 0, 0, 0, 0, x, y],
        ]
    )
    M = w[8:72].reshape(8, 8)
    J = deriv @ np.column_stack(
        [
            D * M[:, 2] + V * M[:, 7],
            V * M[:, 7],
            rhs(0.0, w[:8], mass * EARTH, binary.mu),
        ]
    )
    return target, J, w


def refine(mass, u, tol, binary):
    u = np.asarray(u, dtype=float)
    for i in range(12):
        resid, J, w = evaluate(mass, u, tol, binary)
        norm = np.max(abs(resid))
        if norm < max(8.0e-10, tol * 100):
            return u, w, norm, i
        step = np.linalg.solve(J, -resid)
        if np.max(abs(step)) > 0.01:
            break
        u = u + step
    raise ValueError(f"no convergence at {mass}, residual={norm}, u={u}")


FIELDS = ("x", "y", "x", "y", "vx", "vy", "vx", "vy", "z", "z", "vz", "vz")
COORDS = (0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1)


def state(particles, binary):
    """Relative coordinates of particles or of one tangent vector."""
    A, B = 1 - binary.mu, binary.mu
    a, b, c = particles
    ret = np.empty(12)
    for j, (i, field) in enumerate(zip(COORDS, FIELDS)):
        ra, rb, rc = (getattr(q, field) for q in (a, b, c))
        ret[j] = rc - (A * ra + B * rb) if i else rb - ra
    return ret


def ias(m, u, eps, binary):
    """Obtain full orbit and linear response with REBOUND's own equations."""
    x, yd, t_half = u
    A, B = 1 - binary.mu, binary.mu
    s = simulation(m, x, yd, eps=eps, binary=binary)
    p = m * EARTH
    base = state(s.particles, binary)
    vs = []
    for i, field in zip(COORDS, FIELDS):
        var = s.add_variation()
        # Transform each unit Jacobi basis vector to Cartesian COM coordinates.
        deriv = (-p / (1 + p), -p / (1 + p), 1 / (1 + p)) if i else (-B, A, 0.0)
        for q, val in zip(var.particles, deriv):
            setattr(q, field, val)
        vs.append(var)
    s.integrate(2 * t_half)
    end = state(s.particles, binary)
    M = np.column_stack([state(v.particles, binary) for v in vs])
    return base[:8], end[:8], M[:8, :8], M[8:, 8:]


def dop(m, u, tol, binary):
    sol = shoot(m, u, tol=tol, binary=binary, half=False)
    axis = sol.y[0] + 1j * sol.y[1]
    path = (sol.y[2] + 1j * sol.y[3]) / axis + binary.mu

    def turns(r):
        step = np.angle(r[1:] / r[:-1])
        if max(abs(step)) >= np.pi / 2:
            raise ArithmeticError("insufficient angular sampling")
        return step.sum() / (2 * np.pi)

    winding = np.array([turns(path), turns(path - 1), turns(axis)])
    if np.max(abs(winding - [3, 4, 2])) > 0.01:
        raise ArithmeticError("wrong family")
    z = sol.y[:, -1]
    return (
        sol.y[:8, 0],
        z[:8],
        z[8:72].reshape((8, 8)),
        z[72:].reshape((4, 4)),
    ), winding


def diagnostics(start, end, M, N):
    """Undo the net rotation for both positions and velocities.

    After removing translation the planar block has 8 dimensions. Two
    reciprocal pairs are trivial (+1,+1) from time and axial rotation.
    If k = lambda + 1/lambda for each remaining pair, their sum is
    tr(M)-4 and their sum of squares tr(M^2). In the 4D vertical block
    a rigid tilt contributes 2*cos(phi) to the trace. A real index
    outside [-2,2] implies exponential growth in the linearized model.
    """
    phi = math.atan2(end[1], end[0])
    c, s = math.cos(phi), math.sin(phi)
    R = np.kron(np.eye(4), np.array([[c, s], [-s, c]]))
    closure = np.max(abs(R @ end - start))
    T = R @ M
    total = T.trace() - 4
    d = 2 * (T @ T).trace() - total**2
    if d < 0:
        raise ArithmeticError("complex planar indices")
    k1, k2 = (total + math.sqrt(d)) / 2, (total - math.sqrt(d)) / 2
    kz = N.trace() - 2 * c
    rho = max(abs(np.linalg.eigvals(T)))
    return np.array([k1, k2, kz]), closure, math.degrees(phi), rho, T, N


def branch(masses, tol, eps, stop, binary=REFERENCE):
    previous = []
    for m in masses:
        if stop():
            raise SystemExit("Stopped between mass steps")
        start = np.array([binary.x0, binary.yd0, 2 * np.pi])
        if len(previous) >= 2:
            (b, u0), (a, u1) = previous[-2:]
            start = u1 + (u1 - u0) * (m - a) / (a - b)
        if m == 0 and binary == REFERENCE:
            u = start
            resid = max(abs(evaluate(m, u, tol, binary)[0]))
        else:
            u, _, resid, _ = refine(m, start, tol=tol, binary=binary)
        previous.append((m, u))
        jacobi, winding = dop(m, u, tol, binary)
        d, dc, da, dr, dt, dn = diagnostics(*jacobi)
        i, ic, ia, ir, it, inn = diagnostics(*ias(m, u, eps, binary))
        if max(dc, ic) > 1.0e-7 or max(abs(d - i)) > 1.0e-5:
            raise ArithmeticError(f"Cross-check failed at m={m}")
        yield dict(
            m=m,
            x=u[0],
            yd=u[1],
            half_time=u[2],
            angle_deg=ia,
            half_residual=resid,
            dop_closure=dc,
            ias_closure=ic,
            dop_k1=d[0],
            dop_k2=d[1],
            dop_kz=d[2],
            ias_k1=i[0],
            ias_k2=i[1],
            ias_kz=i[2],
            dop_rho=dr,
            ias_rho=ir,
            max_index_difference=max(abs(d - i)),
            max_matrix_difference=max(np.max(abs(dt - it)), np.max(abs(dn - inn))),
            angle_difference_deg=abs(da - ia),
            rtol=tol,
            epsilon=eps,
            mu=binary.mu,
            e=binary.e,
            winding_A=winding[0],
            winding_B=winding[1],
            binary_turns=winding[2],
        )
