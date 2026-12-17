from measure import *
import zipfile,json
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def f(n,dec=2):return ('%.*f'%(dec,float(n))).replace('.',',')
def name(i):return i[0]+'+'+i[1]
def series(n,source='vin_filtered',start=100,end=450,scale=1e6,offset=100):
 a=raw(n);t=(abs(a['time'])*scale);x=np.linspace(start,end,901)
 return [[round(ti-offset,4),round(y,6)] for ti,y in zip(x,np.interp(x,t,a[source]))]
rs=[];info={};files=set();curves={};rsummary=[]
for i in sets:
 t=[r for r in read('impuls') if r['BD']==i and not r['sim'].startswith('Y')]
 assert len(t)==10
 a=raw('A51');freq=a['frequency'].real;h=20*np.log10(abs(a['h'+i]/a['s'+i]))
 imax=int(h.argmax())
 q=lambda k:max(float(r[k] or 0) for r in t)
 kmax=max(t,key=lambda r:float(r['filter_V']))['sim'][:3]
 ss=[r for r in read('obciazenie') if r['BD']==i];assert len(ss)==3
 um=min(float(r['cm_min_V']) for r in ss)
 sa=next(r for r in read('stopien') if r['sim']=='D30' and r['BD']==i)
 info[i]=[name(i),f(q('filter_V')),kmax,f(q('rd_mJ'),1) if i[1]!='0' else '—',f(q('I2t_A2s')),f(h[imax]),f(sa['min_V'],3),f(um,4)]
 rs.append(dict(B_D=name(i),max_VIN_FILTERED_V=q('filter_V'),case_at_Vmax=kmax,max_rd_mJ=q('rd_mJ'),max_rd_W=q('rd_pk_W'),max_I2t_A2s=q('I2t_A2s'),max_Hlocal_dB=h[imax],peak_Hlocal_Hz=freq[imax],min_D30_V=float(sa['min_V']),min_CM4_V=um))
 a=raw('D30')
 curves[i]=[series(getcode('F01',i),end=420),series(getcode('M01',i),end=420),series(getcode('H01',i),'vin_safe',100,140),series(getcode('T04',i),'5v_cm4',23800,24800,1e6,24000),series('D30','h'+i,460,1000,1e6,500),[[round(np.log10(fi),6),round(yi,5)] for fi,yi in zip(freq,h) if 100<=fi<=100000]]
csvout('porownanie',rs)
for r in [100,220,330,470,680,1000]:
 vals=[]
 for k in ['H01','K01','M01','F01','J01','L01','U01','H02']:
  code=('X'+str(r)+'_' if r!=220 else '')+k+'_B1D1'
  a=raw(code)
  assert abs(a['time'][-1])>.00199
  l=(out/(code+'.log')).read_text(errors='replace')
  assert 'Total elapsed time' in l
  m={z:float(y) for z,y in re.findall(r'^(\w+): .*?=([0-9.e+-]+) ',l,re.M)}
  assert abs(max(a['vin_filtered'])-m['filt'])<.002
  vals.append(dict(sim=code,R_mohm=r,filter_V=m['filt'],rd_mJ=1000*m['ed'],rd_pk_W=max(a['rdamp']**2)*r/1000))
 rsummary.append([str(r),f(max(v['filter_V'] for v in vals)),f(max(v['rd_mJ'] for v in vals),1),f(max(v['rd_pk_W'] for v in vals),0)])
 if r==100:rr=[]
 rr+=vals
csvout('rezystor',rr)
for n,count in [('impuls',96),('obciazenie',27),('stopien',18),('ac',54),('rezystor',48)]:
 rows=read(n);assert len(rows)==count
 files.update(r['sim'] for r in rows)
def table(headers,rows):
 return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+v+'</th>' for v in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+v+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
page=Path('layout.txt').read_text(encoding='utf8')
page=page.replace('%%TABLE%%',table(['B+D','Max VIN_FILTERED [V]','Próba','Max E rez. [mJ]','Max I²t [A²s]','Szczyt lokalny [dB]','Min D30 [V]','Min CM4 [V]'],info.values())).replace('%%RES%%',table(['R [mΩ]','Max VIN_FILTERED [V]','Max E [mJ]','Max P [W]'],rsummary)).replace('%%DATA%%',json.dumps(curves,separators=(',',':')))
Path('Raport.html').write_text(page,encoding='utf8')
with zipfile.ZipFile('RTE40-LTspice.zip','w',zipfile.ZIP_DEFLATED) as z:
 for k in sorted(files):
  log=(out/(k+'.log')).read_text(errors='replace')
  assert 'Total elapsed time' in log
  z.write(out/(k+'.cir'))
  z.writestr('decks/'+k+'.log',re.sub(r'C:\\Users\\[^\n]+\\decks\\','',log))
 for p in ['decks/models.lib','Raport.html','measure.py','layout.txt','package.py','run.py']+ [str(x) for x in Path('.').glob('*.csv')]:z.write(p)
print(len(files),'decks',rsummary)

