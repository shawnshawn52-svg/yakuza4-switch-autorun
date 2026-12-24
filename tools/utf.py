import struct
SZ={0:1,1:1,2:2,3:2,4:4,5:4,6:8,7:8,8:4,0xA:4,0xB:8}
FMT={0:'>B',1:'>b',2:'>H',3:'>h',4:'>I',5:'>i',6:'>Q',7:'>q',8:'>f',0xA:'>I'}
def parse(buf, base=0):
    """buf starts at '@UTF'. returns (name, rows) where rows list of dict col->(value, abs_offset_in_buf or None, type)"""
    assert buf[:4]==b'@UTF'
    t=buf[8:]
    _,rows_off,str_off,data_off,name_off,ncol,rowlen,nrows=struct.unpack('>HHIIIHHI',t[:24])
    def s(o):
        e=t.index(b'\0',str_off+o); return t[str_off+o:e].decode('latin1')
    cols=[];p=24
    for _ in range(ncol):
        fl=t[p]; nm=struct.unpack('>I',t[p+1:p+5])[0]; p+=5
        st=fl&0xf0; ty=fl&0x0f; const=None;coff=None
        if st==0x30:
            coff=p; const=t[p:p+SZ[ty]]; p+=SZ[ty]
        cols.append((s(nm),st,ty,const,coff))
    out=[]
    for r in range(nrows):
        rp=rows_off+r*rowlen; row={}
        for nm,st,ty,const,coff in cols:
            if st==0x50:
                raw=t[rp:rp+SZ[ty]]; off=8+rp; rp+=SZ[ty]
            elif st==0x30: raw=const; off=8+coff
            else: row[nm]=(None,None,ty); continue
            if ty==0xA: v=s(struct.unpack('>I',raw)[0])
            elif ty==0xB: v=raw
            else: v=struct.unpack(FMT[ty],raw)[0]
            row[nm]=(v,off,ty)
        out.append(row)
    return s(name_off), out
def setval(buf, entry, val):
    v,off,ty=entry
    struct.pack_into(FMT[ty],buf,off,val)
