#!/usr/bin/env python3
"""y4usm: rebuild a CRI USM (MPEG-1 video + ADX audio) with
  --video WxH   video re-encoded smaller (MPEG-1, I/P only, keyframes kept where VIDEO_SEEKINFO points)
  --stereo      ADX audio downmixed to 2 channels (same chunk timing)
  --min-frame N video frames smaller than N bytes get zero bytes added at the end (default 1024, 0 = off). MPEG-1 allows
                this, and the game's player can stop on a run of very small frames, which the originals don't have.
Frame count, chunk times and everything else stay. Fixes VIDEO_HDRINFO, AUDIO_HDRINFO, VIDEO_SEEKINFO, CRID.
Usage: usmfix.py in.usm out.usm [--video 640x360] [--stereo] [--q 4] [--min-frame 1024]"""
import struct,sys,subprocess,os,tempfile,argparse,mmap,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import utf
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('--video'); ap.add_argument('--stereo',action='store_true'); ap.add_argument('--q',default='4'); ap.add_argument('--min-frame',type=int,default=1024)
a=ap.parse_args()
_f=open(a.src,'rb'); d=mmap.mmap(_f.fileno(),0,access=mmap.ACCESS_READ); dv=memoryview(d); chunks=[];p=0  # mmap: low RAM use
while p+8<=len(d):
    sig=d[p:p+4]; sz=struct.unpack('>I',d[p+4:p+8])[0]; chunks.append([sig,dv[p+8:p+8+sz]]); p+=8+sz
def pl(b): off=b[1];pad=struct.unpack('>H',b[2:4])[0]; return bytes(b[off:len(b)-pad])
def setpl(i,data):
    b=chunks[i][1]; off=b[1]; pad=(-(off+len(data)))%4
    nb=bytearray(b[:off])+data+bytes(pad); struct.pack_into('>H',nb,2,pad); chunks[i][1]=nb
def own(i): chunks[i][1]=bytearray(chunks[i][1]); return chunks[i][1]
def find(sig,typ): return [i for i,(s,b) in enumerate(chunks) if s==sig and b[7]&3==typ and b[4]==0]
KEYS_MAX=25000
tmp=tempfile.mkdtemp(); notes=[]
vidx=find(b'@SFV',0); vh=find(b'@SFV',1)[0]; vs=find(b'@SFV',3)
own(vh); hb=bytearray(chunks[vh][1][chunks[vh][1][1]:]); h=utf.parse(bytes(hb))[1][0]
keys=[r['ofs_frmid'][0] for r in utf.parse(pl(chunks[vs[0]][1]))[1]] if vs else [0]
if a.video:
    W,H=map(int,a.video.split('x')); nframes=h['total_frames'][0]; fps=h['framerate_n'][0]/h['framerate_d'][0]
    assert len(vidx)==nframes
    with open(tmp+'/in.m1v','wb') as fo:
        for i in vidx: fo.write(pl(chunks[i][1]))
    kf=','.join(f'{max(k-.5,0)/fps:.4f}' for k in keys)  # a time list: new ffmpeg versions reject long expressions
    keyopt=['-force_key_frames',kf]
    if os.name=='nt' and len(kf)>KEYS_MAX:  # Windows limits a command to 32767 characters; ffmpeg 7+ can read an option from a file
        with open(tmp+'/keys.txt','w') as fk: fk.write(kf)
        keyopt=['-/force_key_frames',tmp+'/keys.txt']
    subprocess.run(['ffmpeg','-v','error','-y','-f','mpegvideo','-r',str(fps),'-i',tmp+'/in.m1v','-vf',f'scale={W}:{H}:flags=bicubic',
        '-c:v','mpeg1video','-q:v',a.q,'-bf','0','-g','100000',*keyopt,'-sc_threshold','1000000000',
        '-r',str(fps),'-f','mpeg1video',tmp+'/out.m1v'],check=True)
    o=open(tmp+'/out.m1v','rb').read(); starts=[];i=0;pend=None
    while True:
        j=o.find(b'\x00\x00\x01',i)
        if j<0: break
        c=o[j+3]
        if c in (0xB3,0xB8) and pend is None: pend=j
        if c==0x00: starts.append(pend if pend is not None else j); pend=None
        i=j+3
    ov=memoryview(o); pics=[ov[starts[k]:(starts[k+1] if k+1<len(starts) else len(o))] for k in range(len(starts))]
    assert len(pics)==nframes,(len(pics),nframes)
    small=sum(len(x)<a.min_frame for x in pics)
    for n,i in enumerate(vidx): setpl(i,bytes(pics[n]).ljust(a.min_frame,b'\0'))
    for k,v in (('width',W),('height',H),('mat_width',W),('mat_height',H),('disp_width',W),('disp_height',H)): utf.setval(hb,h[k],v)
    utf.setval(hb,h['ixsize'],max(len(chunks[i][1])+8 for i in vidx))
    chunks[vh][1][chunks[vh][1][1]:]=hb; notes.append(f'video {W}x{H}, {small} of {nframes} frames padded')
if a.stereo:
    aidx=find(b'@SFA',0); ah=find(b'@SFA',1)[0]
    own(ah); ahb=bytearray(chunks[ah][1][chunks[ah][1][1]:]); ahr=utf.parse(bytes(ahb))[1][0]
    ch=ahr['num_channels'][0]
    if ch>2:
        raw=[pl(chunks[i][1]) for i in aidx]; hdr=raw[0]; assert hdr[:2]==b'\x80\x00' and hdr[7]==ch
        open(tmp+'/in.adx','wb').write(b''.join(raw))
        subprocess.run(['ffmpeg','-v','error','-y','-i',tmp+'/in.adx','-ac','2','-c:a','adpcm_adx','-f','adx',tmp+'/st.adx'],check=True)
        st=open(tmp+'/st.adx','rb').read(); st=st[struct.unpack('>H',st[2:4])[0]+4:]
        nh=bytearray(hdr); nh[7]=2; setpl(aidx[0],bytes(nh)); pos=0
        for i,r in zip(aidx[1:],raw[1:]):
            if len(r)%(18*ch)==0 and not (len(r)==18 and r[:2]==b'\x80\x01'):
                n=len(r)//(18*ch)*36; setpl(i,st[pos:pos+n]); pos+=n
            elif r[:2]==b'\x80\x01': setpl(i,r)
            else: raise SystemExit(f'odd audio chunk {len(r)}')
        utf.setval(ahb,ahr['num_channels'],2); chunks[ah][1][chunks[ah][1][1]:]=ahb
        notes.append(f'audio {ch}ch->2ch (encoded {len(st)} B, used {pos} B)')
pos=[];p=0
for s,b in chunks: pos.append(p); p+=8+len(b)
total=p
if vs:
    own(vs[0]); sb=bytearray(chunks[vs[0]][1][chunks[vs[0]][1][1]:])
    for r in utf.parse(bytes(sb))[1]: utf.setval(sb,r['ofs_byte'],pos[vidx[r['ofs_frmid'][0]]])
    chunks[vs[0]][1][chunks[vs[0]][1][1]:]=sb
for ci,(s,b) in enumerate(chunks):
    if s==b'CRID':
        b=own(ci)
        cb=bytearray(b[b[1]:]); rows=utf.parse(bytes(cb))[1]; utf.setval(cb,rows[0]['filesize'],total)
        for r in rows[1:]:
            sig=struct.pack('>I',r['stmid'][0]); size=sum(8+len(bb) for ss,bb in chunks if ss==sig)
            if size: utf.setval(cb,r['filesize'],size)
        b[b[1]:]=cb
with open(a.dst,'wb') as f:
    for s,b in chunks: f.write(s+struct.pack('>I',len(b))+b)
shutil.rmtree(tmp,ignore_errors=True)
print(os.path.basename(a.src),'->',os.path.basename(a.dst),f'{len(d)/1e6:.1f} -> {total/1e6:.1f} MB;','; '.join(notes))
