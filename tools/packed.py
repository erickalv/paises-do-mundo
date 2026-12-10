"""Reads the packed geometry files of the app (see pack-assets.mjs): globe.bin (GLB2, or the older GLB1)."""
import struct
import numpy as np


def _planes16(b, off, n, delta=True):
    lo = np.frombuffer(b, np.uint8, n, off).astype(np.uint16)
    hi = np.frombuffer(b, np.uint8, n, off + n).astype(np.uint16)
    v = (lo | (hi << 8))
    if delta:
        v = np.cumsum(v, dtype=np.uint64).astype(np.uint16)  # differences wrap at 16 bits
    return v.view(np.int16), off + 2 * n


def read_globe(path):
    """positions (nv x 3 floats on the unit sphere), piece of each vertex, triangle indices (ni)"""
    b = open(path, 'rb').read()
    nv, ni, ns = struct.unpack_from('<III', b, 4)
    if b[:4] == b'GLB1':
        pos = np.frombuffer(b, '<f4', nv * 3, 16).reshape(-1, 3)
        pid = np.frombuffer(b, '<u2', nv, 16 + nv * 12)
        off = 16 + nv * 12 + nv * 2 + (2 if nv % 2 else 0)
        return pos, pid, np.frombuffer(b, '<u4', ni, off)
    off = 16
    xyz = []
    for _ in range(3):
        v, off = _planes16(b, off, nv); xyz.append(v.astype(np.float32) / 32767)
    pid, off = _planes16(b, off, nv)
    p = [np.frombuffer(b, np.uint8, ni, off + k * ni).astype(np.int64) << (8 * k) for k in range(4)]
    codes = (p[0] | p[1] | p[2] | p[3]).astype(np.int64)
    idx = np.empty(ni, np.int64); hw = -1
    for t in range(ni):
        v = (hw + 1 - codes[t]) & 0xFFFFFFFF; idx[t] = v
        if v > hw: hw = v
    return np.stack(xyz, 1), pid.view(np.uint16), idx
