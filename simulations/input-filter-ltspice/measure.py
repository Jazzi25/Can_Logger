from pathlib import Path
import numpy as np,re,csv
out=Path('decks')
def raw(k):
 data=(out/(k+'.raw')).read_bytes()
 head,body=data.split('Binary:\n'.encode('utf-16le'),1)
 h=head.decode('utf-16le')
 ns=[l.split()[1].lower().replace('v(','').replace('i(','').strip(')') for l in h.split('Variables:')[-1].strip().splitlines()]
 m=int(re.search(r'No. Points:\s*(\d+)',h)[1])
 ar=np.frombuffer(body,dtype=('<c16' if 'complex' in h else '<f8')).reshape(m,len(ns))
 assert m>100 and np.isfinite(ar).all()
 return dict(zip(ns,ar.T))
sets='22 12 21 02 11 20 01 10 00'.split()
hot='H01 L01 K01 N01 U01 M01 J01 F01 H02 S01'.split()
def getcode(j,i):
 s=j+'_B'+i[0]+'D'+i[1]
 if j=='M01' and i in ['00','01']:return 'Z'+s[1:]
 if j in ['T03','T04'] and (out/('R'+s[1:]+'.cir')).exists():return 'R'+s[1:]
 return s
def get(j,i):
 k=getcode(j,i)
 l=(out/(k+'.log')).read_text(errors='replace')
 if 'Total elapsed time' not in l:raise ValueError(k)
 return {a:float(y) for a,y in re.findall(r'^(\w+): .*?=([0-9.e+-]+) ',l,re.M)}
def csvout(n,r):
 with open(n+'.csv','w',encoding='utf-8-sig',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=r[0].keys());w.writeheader()
  for a in r:w.writerow({k:(round(v,8) if isinstance(v,float) else v) for k,v in a.items()})
if __name__=='__main__':
 results=[];ac=[];steps=[];loads=[];missing=[]
 for i in sets:
  jn={}
  for j in hot+['T03','T04','T05']+(['Y01','Y02'] if i in ['02','22','11'] else []):
   try:
    code=getcode(j,i);m=get(j,i);data=raw(code)
    t=np.abs(data['time'])
    assert abs(m['filt']-max(data['vin_filtered']))<.002
    if j[0]=='T':
     t0={'T03':.033,'T04':.024,'T05':.023}[j]
     w=(t>=t0-.0001)&(t<=t0+.0048)
     assert abs(min(data['5v_cm4'][w])-m['cmmin'])<.0002
     loads.append(dict(sim=code,BD=i,vin_min_V=m['fmin'],vin_max_V=m['fmax'],cm_min_V=m['cmmin'],cm_max_V=m['cmmax'],buck_min_V=m['bmin'],buck_max_V=m['bmax'],iin_pk_A=m['iin'],rd_mJ=m['ed']*1000))
     print(j,i,round(m['cmmin'],5),round(m['cmmax'],5),round(m['fmin'],4)) if i=='22' else None
    else:
     assert t[-1]>.00199
     results.append(dict(sim=code,BD=i,safe_V=m['safe'],filter_V=m['filt'],damp_V=max(data['damp']) if int(i[1]) else '',HVBIAS_V=m['hv'],iin_A=m['iin'],I2t_A2s=m['i2t'],IL5_A=m['i5'],rd_mJ=1000*m['ed'] if int(i[1]) else 0,rd_pk_W=max(data['rdamp']**2)*.22))
     jn[j]=m['filt']
   except Exception as e:missing.append((i,j,str(e)[:70]))
  print(i,' '.join(str(round(x,2)) for x in jn.values()))
  for j in ['A30','A51','B30','B51','C30','C51','D30','D51']:
   try:
    a=raw(j)
    if j[0]=='D':
     t=np.abs(a['time']);f=a['h'+i];assert t[-1]>.00299
     steps.append(dict(sim=j,BD=i,pre_V=float(np.interp(.00045,t,f)),min_V=min(f),max_V=max(f),steady_V=float(np.interp(.00198,t,f)),overshoot_mV=1000*(max(f)-f[0])))
    else:
     f=a['frequency'].real;h=20*np.log10(abs(a['h'+i]));z=abs(a['z'+i]);assert f[-1]>999990
     ac.append(dict(sim=j,BD=i,Hmax_dB=max(h),Hpeak_Hz=f[h.argmax()],Zmax_ohm=max(z),Zpeak_Hz=f[z.argmax()],H295k_dB=np.interp(295098,f,h),H400k_dB=np.interp(400000,f,h)))
   except Exception as e:missing.append((i,j,str(e)[:65]))
 for n,r in [('impuls',results),('ac',ac),('stopien',steps),('obciazenie',loads)]:
  if r:csvout(n,r)
  print(n,len(r))
 print('MISSING',missing[:12])

