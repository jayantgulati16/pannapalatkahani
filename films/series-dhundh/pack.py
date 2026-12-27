import gzip,json,struct,numpy as np
A='/home/claude/h3d/lib/ara/'
def load(f):
    b=gzip.open(A+f).read(); n=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+n]); o=8+n; o+=(-o)%4
    T={'Uint32Array':'<u4','Float32Array':'<f4','Uint8Array':'u1','Int16Array':'<i2','Uint16Array':'<u2','Int8Array':'i1','Int32Array':'<i4'}
    return h['meta'],{a['name']:np.frombuffer(b,T[a['type']],a['length'],o+a['offset']) for a in h['arrays']}
