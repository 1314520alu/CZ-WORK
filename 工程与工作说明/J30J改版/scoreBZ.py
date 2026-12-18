import json
from pathlib import Path
import numpy as np, shapely as sh, math, csv
from zimBY import solve
def getrows(v):
 rows=[]
 for line in Path(f'route{v}.epcb2').read_text(encoding='utf-8').splitlines():
  if '||' in line:
   header,body=line.rstrip('|').split('||',1)
   rows.append((json.loads(header),json.loads(body)))
 return rows
def center(rows,n):
 lines=[sh.LineString([(b['startX']*.0254,b['startY']*.0254),(b['endX']*.0254,b['endY']*.0254)]) for a,b in rows if a['type']=='LINE' and b['layerId']==17 and b['netName']==n]
 line=sh.line_merge(sh.union_all(lines))
 assert line.geom_type=='LineString'
 if line.coords[0][1]>140:line=sh.reverse(line)
 return line
with open('BZ-spacing.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['版本','CAN','L4线宽 mm','最小边距 mm','最大近邻边距 mm','距过孔前6mm内最大近邻边距 mm','主段边距0.47±0.03mm占比 %','近邻边距大于1mm占比 %'])
 for label,width in [('BY',.204),('BZ',.1524)]:
  rs=getrows(label)
  for u in [1,2]:
   h,l=[center(rs,f'CAN{u}_{s}') for s in 'HL']
   def g(a,b):
    x=np.linspace(0,a.length,math.ceil(a.length/.005)+1);y=sh.distance(sh.line_interpolate_point(a,x),b)-width
    return x,y
   x,y=[np.concatenate(z) for z in zip(g(h,l),g(l,h))]
   line=[label,u,width,round(h.distance(l)-width,4),round(y.max(),4),round(y[x<=6].max(),4),round(100*np.mean((y>=.44)&(y<=.50)),1),round(100*np.mean(y>1),1)]
   print(line);w.writerow(line)
   if label=='BZ':
    assert h.distance(l)-width>.4 and abs(h.length-l.length)<.001
    assert y[x<=6].max()<1
for r in [.64,.80,.90,1.1]:
 print('Z',r,round(solve(.1524,.4726,r,mesh=.0045),2),round(solve(.1524,.4726,r,mesh=.0045,upper=True),2))
