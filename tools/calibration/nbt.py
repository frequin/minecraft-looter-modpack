"""Minimal NBT reader (gzipped .nbt templates, big-endian)."""
import gzip, struct

def read_nbt(path):
    with open(path, 'rb') as f:
        data = f.read()
    if data[:2] == b'\x1f\x8b':
        data = gzip.decompress(data)
    r = _R(data)
    t = r.u8()
    r.str_()
    return r.payload(t)

class _R:
    def __init__(s, d): s.d = d; s.i = 0
    def take(s, n): v = s.d[s.i:s.i+n]; s.i += n; return v
    def u8(s): return s.take(1)[0]
    def i8(s): return struct.unpack('>b', s.take(1))[0]
    def i16(s): return struct.unpack('>h', s.take(2))[0]
    def i32(s): return struct.unpack('>i', s.take(4))[0]
    def i64(s): return struct.unpack('>q', s.take(8))[0]
    def str_(s):
        n = struct.unpack('>H', s.take(2))[0]
        return s.take(n).decode('utf-8', 'replace')
    def payload(s, t):
        if t == 1: return s.i8()
        if t == 2: return s.i16()
        if t == 3: return s.i32()
        if t == 4: return s.i64()
        if t == 5: return struct.unpack('>f', s.take(4))[0]
        if t == 6: return struct.unpack('>d', s.take(8))[0]
        if t == 7: n = s.i32(); s.take(n); return None
        if t == 8: return s.str_()
        if t == 9:
            et = s.u8(); n = s.i32()
            return [s.payload(et) for _ in range(n)]
        if t == 10:
            out = {}
            while True:
                tt = s.u8()
                if tt == 0: return out
                k = s.str_(); out[k] = s.payload(tt)
        if t == 11: n = s.i32(); s.take(4*n); return None
        if t == 12: n = s.i32(); s.take(8*n); return None
        raise ValueError(t)
