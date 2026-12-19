import numpy as np
from scipy import ndimage as nd
def border(a, land):
    """cells whose label differs from a right/down neighbour (both land, labels > 0)"""
    b = np.zeros(a.shape, bool)
    d = (a[:, :-1] != a[:, 1:]) & (a[:, :-1] > 0) & (a[:, 1:] > 0)
    b[:, :-1] |= d; b[:, 1:] |= d
    d = (a[:-1] != a[1:]) & (a[:-1] > 0) & (a[1:] > 0)
    b[:-1] |= d; b[1:] |= d
    return b
def dist(b):
    return nd.distance_transform_edt(~b) if b.any() else np.full(b.shape, 9999.0)
