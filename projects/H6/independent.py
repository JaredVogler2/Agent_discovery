"""H6 independent review. Run without investigator code or data."""
import itertools
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq, minimize_scalar


def models(g, H, eps=0):
    x = np.array([-2., -1., 0., 1., g+1, g+2, g+3, g+4])
    age = x + H*(x > 1) + eps
    rev = PchipInterpolator(x, age, extrapolate=False)
    def invert(t):
        y = np.asarray(t)
        return np.array([rev.solve(z)[0] for z in y.ravel()]).reshape(y.shape)
    return [lambda t: np.interp(t, age, x), PchipInterpolator(age, x), invert]


def grid(q, func):
    t = q*(np.arange(256)[:, None]/256+np.arange(1+int(1/q))[None, :])
    mask = (t > 0) & (t <= 1)
    x = np.zeros_like(t)
    x[mask] = (func(t[mask])-func(t[mask]-q))/q
    return x.max(axis=1)


def envelopes(q, func):
    def rate(t):
        return (func(t)-func(t-q))/q
    peak = minimize_scalar(lambda t: -rate(t), bounds=(0., 1.), method='bounded',
                           options={'xatol': 1e-13})
    t = 0 if q == 1 else brentq(lambda z: rate(z)-rate(z+q), 0., 1.-q)
    return rate(t), -peak.fun


if __name__ == '__main__':
    for q in (.05, .125, .25, 1/3, .5, 2/3, .75, .9, 1.):
        counts = np.zeros((2, 2), dtype=int)
        unique = []
        for g, H in itertools.product((.25, 1., 4.), (.25, 1., 4., 16.)):
            bounds = []
            for k, fn in enumerate(models(g, H)[1:]):
                lo, hi = envelopes(q, fn)
                s = grid(q, fn)
                assert lo <= min(s)+1e-9 and hi >= max(s)-1e-9
                counts[k] += np.array([lo, hi]) >= 1.1-1e-10
                bounds.extend([lo, hi])
            if bounds[1] < 1.1-1e-10 and bounds[2] >= 1.1-1e-10:
                unique.append((g, H))
        print(q, counts.tolist(), unique)
    for H in (0, 4):
        s = np.array([[grid(.25, fn) for fn in models(1, H, np.array(eps))]
                      for eps in itertools.product((-.01, .01), repeat=8)])
        print(H, s.min((0, 2)), s.max((0, 2)), (s >= 1.1-1e-10).sum((0, 2)))
