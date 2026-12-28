"""Offline IWAD asset compiler. No simulator, renderer, or runtime dependency."""
import io, mido, sys, struct as st, math, hashlib, zipfile, array, random
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parents[1]
out=bytearray(300000)
def words(nums):
 a=array.array('I',(int(n)&0xffffffff for n in nums))
 if sys.byteorder!='little':a.byteswap()
 return a.tobytes()
def add(b):
 out.extend(b'\0'*(-len(out)%4))
 p=len(out)
 out.extend(b)
 return p
def put(i,v):st.pack_into('<I',out,i*4,v)
def name(n):return n.split(b'\0')[0].decode('latin1').upper()
def u32(b,i=0):return st.unpack_from('<I',b,i)[0]
def entries(b,fmt):return list(st.iter_unpack('<'+fmt,b))
def groups(l):return words(n for r in l for n in r)
@lru_cache(None)
def pic(w,h,x,y,b):
 return add(words([w,h,x,y])+b)
def read_patch(b):
 w,h,x,y=st.unpack_from('<4h',b)
 assert 0<w<=2048 and 0<h<=2048
 ras=bytearray([255])*(w*h)
 for col in range(w):
  off=u32(b,8+4*col)
  prev=-1
  while b[off]!=255:
   top,size=b[off:off+2]
   if top<=prev:top+=prev
   prev=top
   for j,c in enumerate(b[off+3:off+3+size]):
    if j+top<h:ras[(j+top)*w+col]=c if c!=255 else 0
   off+=size+4
 return w,h,x,y,bytes(ras)
def record(i,seq):
 return words([i,len(seq)//4])+seq

def music(i,raw):
 # Convert the supplied MIDI stream to timestamped note events.
 seq=mido.MidiFile(file=io.BytesIO(raw),clip=True)
 t=0
 prog=[0]*16
 volume=[100]*16
 rows=[]
 for msg in seq:
  t+=msg.time
  if msg.type=='program_change':prog[msg.channel]=msg.program
  if msg.type=='control_change' and msg.control==7:volume[msg.channel]=msg.value
  if msg.type not in ('note_on','note_off'):continue
  ch=msg.channel
  vel=msg.velocity*volume[ch]//127 if msg.type=='note_on' else 0
  rows.extend([round(t*140),ch+(msg.note<<8)+(vel<<16)+(prog[ch]<<24)])
 rows.extend([round(t*140)+1,0xffffffff])
 put(1100+i,add(words(rows)))

def export(src,phase):
 n,p=st.unpack_from('<II',src,4)
 lumps=[(name(k),src[j:j+s]) for j,s,k in entries(src[p:p+n*16],'II8s')]
 wad=dict(lumps)
 @lru_cache(None)
 def patch(k):return read_patch(wad[k])
 @lru_cache(None)
 def graphic(k):
  return pic(*patch(k)) if k in wad else 0
 pal=wad['PLAYPAL']
 cm=wad['COLORMAP']
 for i,c in enumerate(cm[:8192]):
  r,g,b=pal[3*c:3*c+3]
  put(60000+i,0xff000000|(r<<16)|(g<<8)|b)
 names=[name(s) for (s,) in entries(wad['PNAMES'][4:],'8s')]
 textures={}
 for tex in ('TEXTURE1','TEXTURE2'):
  if tex not in wad:continue
  b=wad[tex]
  for i in range(u32(b)):
   j=u32(b,4+4*i)
   k,_,w,h,_,num=st.unpack_from('<8sIHHIH',b,j)
   textures[name(k)]=(w,h,entries(b[j+22:j+22+num*10],'hhHHH'))
 @lru_cache(None)
 def texture(k):
  if k in ('','-'):return 0
  if k not in textures:
   print('absent texture',k)
   return 0
  w,h,patches=textures[k]
  tex=bytearray([255])*(w*h)
  for x,y,idx,_,_ in patches:
   pw,ph,_,_,b=patch(names[idx])
   if len(patches)==1:y=0
   for row in range(max(0,-y),min(ph,h-y)):
    lo=max(0,-x)
    hi=min(pw,w-x)
    start=(y+row)*w+x
    for col in range(lo,hi):
     c=b[row*pw+col]
     if c!=255:tex[start+col]=c
  return pic(w,h,0,0,bytes(tex))
 @lru_cache(None)
 def flat(k):
  if k=='F_SKY1':return 0
  return pic(64,64,0,0,wad[k][:4096])
 put(100+phase,graphic('TITLEPIC'))
 print('phase',phase,'sha256',hashlib.sha256(src).hexdigest())
 for idx,(key,_) in enumerate(lumps):
  if key!='THINGS':continue
  lv=lumps[idx-1][0]
  num=(int(lv[1])-1)*9+int(lv[3])-1 if phase==1 else 35+int(lv[3:])
  b=[t[1] for t in lumps[idx:idx+8]]
  things=entries(b[0],'hhhHH')
  lines=entries(b[1],'7H')
  sides=entries(b[2],'hh8s8s8sH')
  verts=entries(b[3],'hh')
  segs=entries(b[4],'6H')
  subs=entries(b[5],'2H')
  nodes=entries(b[6],'4h16x2H')
  sectors=entries(b[7],'hh8s8shHH')
  assert len(lines)<=8192 and len(things)<=2048 and len(nodes)<4096 and len(sectors)<1024
  def subsec(n):
   seg=segs[n][0:6]
   return sides[lines[seg[3]][5+seg[4]]][5]
  ss=[subsec(n) for _,n in subs]
  sky=texture('SKY'+(lv[1] if phase==1 else '1' if num<47 else '2' if num<56 else '3'))
  data=record(67000,words([len(lines),len(sectors),len(things),num,3,len(nodes),sky]))
  walls=[]; offsets=[]; adjacency=[[] for _ in sectors]
  for li,(u,v,flags,special,tag,f,r) in enumerate(lines):
   x,y=verts[u]; X,Y=verts[v]
   def side(i):
    if i==65535:return 65535,[0,0,0],[0,0]
    dx,dy,hi,lo,mid,sec=sides[i]
    return sec,[texture(name(k)) for k in (mid,hi,lo)],[dx,dy]
   left,fa,fo=side(f)
   right,ba,bo=side(r)
   walls.append([x,y,X,Y,left,right,flags,special,tag,math.isqrt((X-x)**2+(Y-y)**2),*fa,*ba])
   offsets.append([*fo,*bo])
   if left!=right:
    if left!=65535:adjacency[left].append(li)
    if right!=65535:adjacency[right].append(li|8192)
  links=[]; lists=[]
  for l in adjacency:
   lists.append([len(links),len(l)])
   links+=l
  data+=record(131072,groups(walls))
  data+=record(262144,groups((f,c,flat(name(a)),flat(name(d)),light,s,t,0) for f,c,a,d,light,s,t in sectors))
  data+=record(294912,groups([*t,*([0]*11)] for t in things))
  data+=record(500000,groups([*t,0,0] for t in nodes))
  data+=record(533000,words(ss))
  data+=record(540000,groups(lists))
  data+=record(550000,words(links))
  data+=record(570000,groups(offsets))+words([0,0])
  put(num,add(data))
  print(lv,len(lines),len(sectors),len(things),len(nodes),len(links))
 for i in range(36 if phase==1 else 32):
  mapid=i if phase==1 else i+36
  key='WILV%d%d'%divmod(i,9) if phase==1 else 'CWILV%02d'%i
  put(600+mapid,graphic(key))
  song='D_E%dM%d'%(i//9+1,i%9+1) if phase==1 else [k for k in wad if k.startswith('D_')][i]
  music(mapid,wad[song])
 if phase==1:
  music(68,wad['D_INTRO'])
  music(69,wad['D_INTER'])
  for i in range(4):put(420+i,graphic('M_EPI'+str(i+1)))
  return
 music(70,wad['D_DM2TTL'])
 music(71,wad['D_DM2INT'])
 # Small oscillator tables for the MIDI player. No recorded music here.
 rng=random.Random(257)
 def waves(a):
  v=math.sin(a)
  return (v,.72*v+.22*math.sin(2*a)+.06*math.sin(3*a),.6*v+.23*math.sin(3*a)+.1*math.sin(5*a)+.07*math.sin(7*a),.61*v+.24*math.sin(2*a)+.15*math.sin(4*a),math.tanh(2.8*v),.69*v+.22*math.sin(4*a)+.09*math.sin(6*a),math.asin(v)*2/math.pi,rng.uniform(-1,1))
 for j in range(256):
  for i,v in enumerate(waves(j*2*math.pi/256)):out[6000+256*i+j]=128+round(120*v)
 for i in range(128):put(1200+i,round(2**24*440*2**((i-69)/12)/11025))
 for row in (root/'tools/labels.txt').read_text().splitlines():
  if row.startswith('#'):continue
  slot,label=row.split(' ',1)
  j=10000+int(slot)*64
  out[j:j+len(label)]=label.encode()
 for i in range(68):
  label='E%dM%d'%(i//9+1,i%9+1) if i<36 else 'MAP%02d'%(i-35)
  j=10000+(100+i)*64
  out[j:j+len(label)]=label.encode()
 for i,s in enumerate(['MISLA1','PLSSA0','BFS1A0','BAL1A0','BAL2A0','BAL7A1A5','PUFFA0','BLUDA0','PUFFB0','PLSSA0','MISLB0'],5101):
  for frame in range(8):
   k='MISL'+'BCDD'[frame%4]+'0' if i==5111 else s
   ptr=graphic(k)
   if i in [5109,5110]:
    w,h,x,y,b=patch(k)
    # Small droplets get their own transparency mask.
    w,h,x,y=11,9,5,5
    colors=[(18,142,255),(63,201,255),(201,248,255),(247,255,255)]
    ink=[min(range(255),key=lambda j:sum((pal[j*3+k]-col[k])**2 for k in range(3))) for col in colors]
    pattern=['....01.....','...123..0..','..12332..1.','.0123210...','..01210..2.','1..010..32.','.2...2.....','...1...1...','....0......']
    b=bytes(255 if c=='.' else ink[int(c)] for c in ''.join(pattern))
    ptr=pic(w,h,x,y,b)
   put(10000+i*8+frame,ptr)
 put(416,graphic('M_SAVEG'))
 put(417,graphic('M_LOADG'))
 put(418,graphic('M_RDTHIS'))
 put(419,graphic('INTERPIC'))
 put(424,graphic('M_OPTTTL'))
 put(425,graphic('WIF'))
 put(426,graphic('WIOSTK'))
 put(427,graphic('WIOSTI'))
 put(428,graphic('WITIME'))
 put(429,graphic('WISCRT2'))
 def atlas(j,keys):
  for i,k in enumerate(keys.split()):put(j+i,graphic(k))
 atlas(430,'WIPCNT WICOLON WIPAR WIENTER')
 for digit in range(10):put(440+digit,graphic('WINUM'+str(digit)))
 atlas(110,'STBAR STARMS STTPRCNT STTMINUS STFDEAD0 STFKILL0 STFOUCH0 STFEVL0 STFGOD0')
 for j,prefix in [(120,'STTNUM'),(130,'STYSNUM'),(140,'STGNUM'),(150,'STKEYS')]:
  for i in range(10):put(j+i,graphic(prefix+str(i)))
 for i in range(5):
  for j in range(3):put(160+i*3+j,graphic(f'STFST{i}{j}'))
 for i,prefix in enumerate(['','PUNG','PISG','SHTG','CHGG','MISG','PLSG','BFGG','SAWG','','SHT2']):
  if not prefix:continue
  for j,c in enumerate('ABCDEFGHIJ'):put(200+i*16+j,graphic(prefix+c+'0'))
  for j,c in enumerate('ABCD'):put(200+i*16+10+j,graphic(prefix[:3]+'F'+c+'0'))
 atlas(400,'M_DOOM M_SKULL1 M_SKULL2 M_NGAME M_EPISOD M_SKILL M_JKILL M_ROUGH M_HURT M_ULTRA M_NMARE M_PAUSE M_NEWG M_QUITG M_OPTION')
 for i in range(33,96):put(500+i,graphic('STCFN%03d'%i))
 for i,s in enumerate('PISTOL SHOTGN PUNCH RLAUNC PLASMA BFG SAWFUL FIRXPL DOROPN PLPAIN ITEMUP PLDETH NOWAY SWTCHN SGCock BAREXP'.upper().split(),1):
  raw=wad['DS'+s]
  rate=st.unpack_from('<H',raw,2)[0]
  buf=raw[24:-16]
  if rate!=11025:buf=bytes(buf[j*rate//11025] for j in range(len(buf)*11025//rate))
  put(50000+i,add(words([len(buf)])+buf))
 for row in (root/'tools/sprites.txt').read_text().splitlines():
  t,family,c,hp=row.split()
  t=int(t)
  if t>4095 or t in (14,87,89):continue
  def sprite(c,direction='1'):
   code=c+direction
   for k in [family+c+'0',family+code]:
    if k in wad:return graphic(k)
   for key in wad:
    if key.startswith(family) and len(key)==8:
     if key[4:6]==code:return graphic(key)
     if key[6:]==code:return graphic(key)|0x80000000
   return 0
  fallback=sprite(c)
  if int(hp)<1000 and t not in (72,88,2035) or t in (7,16,3003):
   table=[sprite(f,str(r)) or sprite(f) or fallback for f in 'ABCDEFG' for r in range(1,9)]
   put(51000+t,add(words(table)))
  # Death frame labels in the same order as the IWAD sprite sequences.
  deaths=dict(POSS='HIJKL',SPOS='HIJKL',TROO='IJKLM',SARG='IJKLMN',HEAD='GHIJKL',
    BOSS='IJKLMNO',BOS2='IJKLMNO',VILE='QRSTUVWXYZ',SKEL='LMNOPQ',FATT='KLMNOPQRST',
    CPOS='HIJKLMN',SPID='IJKLMNOPQRS',BSPI='JKLMNOP',CYBR='GHIJKLMNOP',SSWV='IJKLM',
    SKUL='FGHIJK',PAIN='HIJKLM',KEEN='BCDEFGHIJKLM')
  frames=deaths.get(family,'')
  dead=sprite(frames[-1]) if frames else fallback
  if frames and c=='A':
   steps=[sprite(frames[j*(len(frames)-1)//5]) or dead for j in range(6)]
   if family in ('SKUL','PAIN'):steps[-1]=0
   put(55500+t,add(words(steps)))
  for j,f in enumerate([c,'B','C','D','E','F','G','H']):
   val=dead if j==7 else sprite(f) or fallback
   put(10000+t*8+j,val)
if __name__=='__main__':
 with zipfile.ZipFile(sys.argv[1]) as z:
  expected=['7323bcc168c5a45ff10749b339960e98314740a734c30d4b9f3337001f9e703d',
            'a8772e088847032510d97ba2312406a6998f21cbab44d4ff10696faa9c0ecd4b']
  for i in (1,2):
   raw=z.read('freedoom-0.13.0/freedoom%d.wad'%i)
   if hashlib.sha256(raw).hexdigest()!=expected[i-1]:
    raise ValueError('Expected the unmodified Freedoom 0.13.0 release WADs')
   export(raw,i)
 print('asset extent',len(out))
 assert len(out)<=67108864
 with (root/'assets.bin').open('wb') as f:
  f.write(out)
  f.truncate(67108864)
