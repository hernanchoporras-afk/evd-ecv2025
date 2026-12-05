import zipfile, pandas as pd, numpy as np, pathlib
import argparse
parser=argparse.ArgumentParser(description='Verificacion independiente de tablas preliminares (no ejecuta inferencia R).')
parser.add_argument('respaldo'); parser.add_argument('evidencia'); parser.add_argument('salida')
args=parser.parse_args()
root=pathlib.Path(args.salida); z=zipfile.ZipFile(args.respaldo); ev=zipfile.ZipFile(args.evidencia)
for d in ['modelo_preliminar/hechos','modelo_preliminar/dimensiones','modelo_preliminar/evidencia','docs/parte3']:
    (root/d).mkdir(parents=True,exist_ok=True)
key=['DIRECTORIO','SECUENCIA_P','SECUENCIA_ENCUESTA']; hh=key[:2]
def load(prefix, cols):
 n=[i for i in z.namelist() if i.split('/')[-1].startswith(prefix) and i.endswith('.csv')]; assert len(n)==1,n
 return pd.read_csv(z.open(n[0]),sep=';',decimal=',',encoding='utf-8-sig',usecols=cols,low_memory=False)
p=load('Caracteri',key+['P6040','P6051']); e=load('Educaci',key+['P8586','P1088','P1088S1','P8587','P8587S1']); h=load('Condiciones', ['DIRECTORIO','SECUENCIA_ENCUESTA','P9090']).rename(columns={'SECUENCIA_ENCUESTA':'SECUENCIA_P'}); f=load('Fuerza',key+['P6240','P6250','P6260','P6270']); dis=load('Variables disen',['DIRECTORIO','SECUENCIA_P','ORDEN','FEX_C','ESTRATO2020','SEGMENTO']).rename(columns={'ORDEN':'SECUENCIA_ENCUESTA'})
for t,k in [(p,key),(e,key),(h,hh),(f,key),(dis,key)]: assert not t.duplicated(k).any()
assert len(dis)==235350
b=p.loc[p.P6040.isin([15,16]),key+['P6040']].merge(e,on=key,how='left',validate='one_to_one').merge(h,on=hh,how='left',validate='many_to_one')
j=p.loc[p.P6051.eq(1),key].merge(f,on=key,how='left',validate='one_to_one'); j['Ocupacion_ID']=1+j[['P6240','P6250','P6260','P6270']].eq(1).any(axis=1).astype(int); assert len(j)==87060 and j.Ocupacion_ID.eq(2).sum()==61432
m=p.assign(menor=p.P6040.lt(18)).groupby(hh,as_index=False).menor.sum(); m['Composicion_ID']=np.where(m.menor.eq(1),1,2)
b=b.merge(j[hh+['Ocupacion_ID']],on=hh,how='left',validate='many_to_one').merge(m[hh+['Composicion_ID']],on=hh,how='left',validate='many_to_one').merge(dis,on=key,how='left',validate='one_to_one').sort_values(key).reset_index(drop=True)
g=np.full(len(b),np.nan); a=b.P8586.eq(1)&b.P1088.isin([2,3,4]); na=b.P8586.eq(2)&b.P8587.isin([3,4,5]); sin=b.P8586.eq(2)&b.P8587.eq(1); g[a]=b.loc[a,'P1088S1']-1;g[na]=b.loc[na,'P8587S1'];g[sin]=0
t=pd.DataFrame({'Adolescente_ID':np.arange(1,len(b)+1),'Suficiencia_ID':b.P9090,'Ocupacion_ID':b.Ocupacion_ID,'Composicion_ID':b.Composicion_ID,'Edad_ID':b.P6040-14,'Asistencia_ID':b.P8586,'Validez_ID':np.where(np.isnan(g),2,1),'Y':np.maximum(0,b.P6040-6-g),'Y_alt':np.maximum(0,b.P6040-7-g),'Grados_Aprobados':g,'FEX_C':b.FEX_C})
assert len(t)==7792 and t.iloc[:,:7].notna().all().all() and t.FEX_C.gt(0).all() and t.FEX_C.notna().all()
for c in t.columns[:-1]: t[c]=t[c].astype('Int64')
dims={'Dim_Suficiencia':('Suficiencia_ID','Categoria',['Insuficientes','Justo alcanzan','Superan']),'Dim_Ocupacion_Jefe':('Ocupacion_ID','Categoria',['Jefe no ocupado','Jefe ocupado']),'Dim_Composicion':('Composicion_ID','Categoria',['1 menor','2 o mas menores']),'Dim_Adolescente':('Edad_ID','Edad',[15,16]),'Dim_Asistencia':('Asistencia_ID','Categoria',['Estudia','No estudia']),'Dim_Validez':('Validez_ID','Estado',['Calculable','No comparable'])}
for n,(k,l,vals) in dims.items():
 assert set(t[k])==set(range(1,len(vals)+1)); pd.DataFrame({k:range(1,len(vals)+1),l:vals}).to_csv(root/'modelo_preliminar/dimensiones'/f'{n}.csv',index=False)
t.to_csv(root/'modelo_preliminar/hechos/Fact_Adolescentes.csv',index=False)
def evidence(n):return pd.read_csv(ev.open('resultados/inferencia/'+n+'.csv'),sep=';',decimal=',',na_values=['NA'])
refs={'Fact_MediasInferenciales':'01_medias_diseno','Fact_Contrastes':'02_contrastes','Fact_Interacciones':'09_interacciones_Z1_Z2','Fact_BrechasAjustadas':'10_brechas_ajustadas','Fact_AporteFamiliar':'12_aporte_familiar_ajustado','Fact_TamanosCeldas':'13_tamanios_celdas'}
for n,f in refs.items():
 a=evidence(f)
 if n in ('Fact_Interacciones','Fact_BrechasAjustadas','Fact_AporteFamiliar'): a=a.rename(columns={'n':'n_dominio'})
 if n=='Fact_Contrastes': a['n_dominio']=7451
 a.insert(0,'Estimacion_ID',range(1,len(a)+1));a.to_csv(root/'modelo_preliminar/evidencia'/f'{n}.csv',index=False)
v=t[t.Validez_ID.eq(1)]; w=lambda a,c='Y':np.average(a[c].astype(float),weights=a.FEX_C); m=[w(v[v.Suficiencia_ID.eq(k)]) for k in [1,2,3]]; alt=[w(v[v.Suficiencia_ID.eq(k)],'Y_alt') for k in [1,2]]; brute=[v.loc[v.Suficiencia_ID.eq(k),'Y'].mean() for k in [1,2]]
rm=evidence('01_medias_diseno'); rc=evidence('02_contrastes'); ri=evidence('09_interacciones_Z1_Z2'); refn=evidence('13_tamanios_celdas'); vals=[]
def check(n,exp,got,tol=1e-8):
 vals.append(dict(Control=n,Referencia_ZIP=exp,Modelo_CSV=got,Diferencia=got-exp,Tolerancia=tol,Estado='OK' if abs(got-exp)<=tol else 'ERROR'))
for n,e,g in [('Seleccionados',7792,len(t)),('Validos',7717,len(v)),('Excluidos',75,len(t)-len(v)),('Contraste principal',7451,v.Suficiencia_ID.isin([1,2]).sum()),('n insuficientes',3524,v.Suficiencia_ID.eq(1).sum()),('n justo alcanzan',3927,v.Suficiencia_ID.eq(2).sum()),('n superan',266,v.Suficiencia_ID.eq(3).sum()),('Rezago >= 8',97,v.Y.ge(8).sum())]:check(n,e,g,0)
for i in range(3):check('Media '+rm.grupo[i],rm.media_ponderada[i],m[i])
for n,e,g in [('Brecha ponderada',rc.estimacion[0],m[0]-m[1]),('Brecha alternativa',rc.estimacion[2],alt[0]-alt[1]),('Brecha sin ponderar',rc.estimacion[1],brute[0]-brute[1])]:check(n,e,g)
for y in ['Y','Y_alt']:
 for zz,k in [('Z1','Ocupacion_ID'),('Z2','Composicion_ID')]:
  r=ri[(ri.resultado==y)&(ri.variable==zz)].reset_index(drop=True); gg=[]
  for j in [1,2]:
   s=v[v[k].eq(j)]; gg.append(w(s[s.Suficiencia_ID.eq(1)],y)-w(s[s.Suficiencia_ID.eq(2)],y))
  for i,g in enumerate(gg+[gg[1]-gg[0]]):check(y+' '+zz+' '+r.grupo[i],r.estimacion[i],g)
for _,r in refn.iterrows():
 k='Ocupacion_ID' if r.variable=='Z1' else 'Composicion_ID'; d='Dim_Ocupacion_Jefe' if r.variable=='Z1' else 'Dim_Composicion'; j=dims[d][2].index(r.grupo)+1;x=dims['Dim_Suficiencia'][2].index(r.X)+1
 check('n '+r.variable+' '+r.grupo+' '+r.X,r.n_observado,int((v[k].eq(j)&v.Suficiencia_ID.eq(x)).sum()),0)
res=pd.DataFrame(vals);res.to_csv(root/'docs/parte3/validacion_preliminar_python.csv',index=False);assert res.Estado.eq('OK').all(),res[res.Estado.ne('OK')]
pd.DataFrame({'Indicador':['Poblacion expandida seleccionada','Poblacion expandida valida'],'Valor':[t.FEX_C.sum(),v.FEX_C.sum()]}).to_csv(root/'modelo_preliminar/evidencia/Control_Poblacion_Expandida.csv',index=False)
print(len(res),res.Estado.value_counts().to_dict(),res.Diferencia.abs().max(),t.FEX_C.sum(),v.FEX_C.sum())
