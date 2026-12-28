"""Generate the registered AB3 panel. Depths are in mm per 5 minutes."""
import numpy as np

rng = np.random.default_rng(42681)
n = 1000
rain = rng.gamma(1., size=(n,2,24)) * np.exp(rng.normal(0., .25, (n,2,1)))
p = rng.dirichlet(np.ones(3), size=(n,2))
fractions = rng.gamma(8*p[:,:,None,:], size=(n,2,24,3))
truth = rain[...,None] * (fractions / fractions.sum(axis=-1, keepdims=True))
x = rng.uniform(1., 2., (n,3))
changing = rng.uniform(1., 2., size=truth.shape)
np.savez_compressed('inputs.npz', truth=truth, gauge=truth.sum(axis=(2,3)),
                    x=x, stable=truth/x[:,None,None,:], variable=truth/changing)
