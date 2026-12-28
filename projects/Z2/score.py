"""Exact window response up to floating roundoff. Batched independent three-pass fits."""
import csv
import gzip
import io
import numpy as np

rho = .5
eta = .001
eps = .0005
threshold = .15
D = np.genfromtxt("inputs.csv", names=True, delimiter=',').reshape(512, 3)
assert np.all(D['case'] == np.arange(512)[:, None]) and np.all(D['pass'] == np.arange(3))


def cis(x):
    return np.exp(1j*x)


def pair(x, y):
    return np.stack([x, y], axis=-1)


w = pair(D['b'] * cis(D['beta']), D['d'] * cis(D['delta']))
q = D['q'] * cis(D['q_angle'])
s = D['s'] * cis(D['s_angle'])
x = cis(D['pass'] * (2*np.pi/3))
schedules = {'co': pair(x, x), 'counter': pair(x, x.conj())}
for a in (.1, .8, .9):
    schedules[str(a)] = pair(x, (x-a)/(1-a*x))
schedules['random'] = cis(pair(D['x_random'], D['y_random']))


def observe(z, mode):
    g = pair(D['g1'], D['g2']) * (mode != 'matched')
    h = pair(s*q*cis(D['drift'] * (mode == 'drift')), s)
    main = np.sinc(20*g)
    leak = np.where(g == 0, 0., np.sinc(20*(2+g)))
    Y = h*(1+w*z*main) + (h*w*z).conj()*leak
    Y += eps*cis(pair(D['noise1'], D['noise2']))
    Z = z*main*cis(pair(D['encoder1'], D['encoder2']))
    return Y, Z, eps+1.69*rho*np.abs(leak)


def infer(Y, Z, err):
    floor = np.abs(Y[:, :, 1])-err[:, :, 1]
    # This fixed envelope gives a strictly positive floor for every challenge case.
    assert np.all(floor > 0)
    r = Y[:, :, 0]/Y[:, :, 1]
    e = (err[:, :, 0]+np.abs(r)*err[:, :, 1])/floor
    Q = np.min(np.abs(r)+e, axis=1)*(1+rho)/(1-rho)
    residual = (1+rho)*e + eta*rho*(Q[:, None]+np.abs(r))
    A = np.stack([np.ones_like(r), Z[:, :, 0], -r*Z[:, :, 1]], axis=-1)
    cond = np.linalg.cond(A)
    safe = cond <= 1e10
    inv = np.linalg.inv(np.where(safe[:, None, None], A, np.eye(3)))
    a, b, c = (inv @ r[..., None]).squeeze(-1).T
    Ea, Eb, Ec = (np.abs(inv) @ residual[..., None]).squeeze(-1).T
    safe &= np.abs(a) > 1e-10
    a = np.where(safe, a, 1.)
    center = pair(b/a, c)
    radius = pair((Eb+rho*Ea)/np.abs(a), Ec)
    return safe[:, None], center, radius, cond


def main():
    buffer = io.StringIO()
    details = csv.writer(buffer, lineterminator='\n')
    details.writerow('mode schedule case axle cond truth fitted radius error label certified'.split())
    truth = w[:, 0]
    target = np.abs(truth) >= threshold
    stats = []
    for mode in ['matched', 'slip', 'drift']:
        cov = {}
        for schedule, z in schedules.items():
            safe, center, radius, cond = infer(*observe(z, mode))
            fitted = np.abs(center)
            error = np.abs(center-truth)
            pred = fitted >= threshold
            call = safe & ((fitted-radius >= threshold) | (fitted+radius < threshold))
            cov[schedule] = call.mean(axis=1)
            for k in range(512):
                for i in (0, 1):
                    vals = [cond[k], abs(truth[k,i]), fitted[k,i], radius[k,i], error[k,i]]
                    details.writerow([mode,schedule,k,i+1,*[f'{v:.9g}' for v in vals],
                                      int(pred[k,i]) if safe[k,0] else '', int(call[k,i])])
            for name, ix in [('equal',slice(256)),('independent',slice(256,None)),('all',slice(None))]:
                counts = [np.sum(v[ix]) for v in [np.broadcast_to(safe,pred.shape),
                          safe & (pred != target),call,call & (pred != target),safe & (error>radius+1e-9)]]
                stats.append([mode,schedule,name,*counts])
        coverage = cov['counter']
        gap = (coverage-cov['co'])[:256]
        for label,v in [('counter',coverage),('equal gain',gap)]:
            print(mode,label, f'{v.mean():.6f}', 'SE',f'{v.std(ddof=1)/np.sqrt(v.size):.6f}')
    with open('scores.csv','w',newline='') as f:
        tab = csv.writer(f,lineterminator='\n')
        tab.writerow('mode schedule group fits raw_wrong certified wrong missed_disks'.split())
        tab.writerows(stats)
    with open('details.csv.gz','wb') as f:
        f.write(gzip.compress(buffer.getvalue().encode(),mtime=0))


if __name__ == '__main__':
    main()
