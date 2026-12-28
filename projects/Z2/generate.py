"""Draw dimensionless synthetic parameters only. Angles are radians."""
import csv
import numpy as np

rng = np.random.Generator(np.random.PCG64(260228))


def wheel():
    return [rng.choice([0, .1, .2, .45]), rng.uniform(-np.pi, np.pi)]


def gain():
    return [rng.uniform(.7, 1.3), rng.uniform(-np.pi, np.pi)]


with open('inputs.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow('case pass b beta d delta q q_angle s s_angle drift x_random y_random g1 g2 encoder1 encoder2 noise1 noise2'.split())
    for case in range(512):
        b = wheel()
        d = b if case < 256 else wheel()
        q = gain()
        for j in range(3):
            w.writerow([case, j, *b, *d, *q, *gain(), rng.uniform(-.3, .3),
                        *rng.uniform(-np.pi, np.pi, 2), *rng.uniform(-.002, .002, 2),
                        *rng.uniform(-.001, .001, 2), *rng.uniform(-np.pi, np.pi, 2)])
