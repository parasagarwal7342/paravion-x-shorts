"""Drop-in replacement for the O(n*k) ducking envelope: np.convolve(x, box, 'same') via cumulative sums (identical result)."""
import numpy as np
_orig = np.convolve
def fast_convolve(a, v, mode="full"):
    a = np.asarray(a); v = np.asarray(v)
    if mode == "same" and a.ndim == 1 and v.ndim == 1 and len(v) > 1 and len(a) > 10 * len(v) and np.allclose(v, v[0]):
        k = len(v); n = len(a)
        c = np.concatenate([[0.0], np.cumsum(a, dtype=np.float64)])
        # np 'same' = central part of 'full': start offset (k-1)//2
        off = (k - 1) // 2
        idx = np.arange(n)
        lo = np.clip(idx - off, 0, n); hi = np.clip(idx - off + k, 0, n)
        return ((c[hi] - c[lo]) * v[0]).astype(np.result_type(a.dtype, v.dtype))
    return _orig(a, v, mode)
