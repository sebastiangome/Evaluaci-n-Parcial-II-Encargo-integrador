"""Figuras 3 y 6 del informe tras la retroalimentación: Pearson+Spearman y medianas de popularidad por tipo.
Salidas: images/h1_popularidad_vs_calificacion.png e images/informe_popularidad_mediana_por_anio.png
(distinta de h1_popularidad_por_anio.png, que genera generar_graficos_presentacion.py)."""
import os
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
AQUI=os.path.dirname(os.path.abspath(__file__)); IMG=os.path.join(AQUI,'..','images')
d=pd.read_csv(os.path.join(AQUI,'..','data','catalogo_clean_dashboard.csv'))
B,O='#4f8ff7','#f59e0b'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'font.size':9})
c=d[d.vote_count>0]; m=c[c.type=='Movie']
# F3: dispersión con Pearson y Spearman
fig,ax=plt.subplots(figsize=(6.4,3.6)); ax.scatter(m.vote_average,m.popularity.clip(lower=0.01),s=3,alpha=.25,color=B,edgecolors='none')
ax.set_yscale('log'); ax.set_xlabel('Calificación promedio (escala 0 a 10, películas con votos)'); ax.set_ylabel('Popularidad (índice, escala log)')
p=m.popularity.corr(m.vote_average); s=m.popularity.corr(m.vote_average,method='spearman')
ax.text(.02,.97,f'Pearson r = {p:.2f}\nSpearman ρ = {s:.2f}\nn = {len(m):,}'.replace(',','.').replace('.',',',2) if False else f'Pearson r = {p:.2f}'.replace('.',',')+'\n'+f'Spearman ρ = {s:.2f}'.replace('.',',')+f'\nn = {len(m):,}'.replace(',','.'),transform=ax.transAxes,va='top',fontsize=8.5,bbox=dict(fc='white',ec='#ccc',boxstyle='round'))
fig.savefig(os.path.join(IMG,'h1_popularidad_vs_calificacion.png'),dpi=200,bbox_inches='tight'); plt.close(fig)
# F6: mediana de popularidad por año y tipo (dos paneles, cada tipo con su escala)
y=c[c.release_year.between(2010,2025)].groupby(['release_year','tipo_es']).popularity.median().unstack()
fig,axs=plt.subplots(1,2,figsize=(6.4,3.0))
for a,t,col in zip(axs,['Películas','Series'],[B,O]):
    a.plot(y.index,y[t],color=col,lw=2); a.set_title(t,fontsize=9.5); a.set_xticks(range(2010,2026,5)); a.set_xlabel('Año de estreno')
    a.set_ylim(0,y[t].max()*1.15)
axs[0].set_ylabel('Popularidad mediana (índice)')
fig.suptitle('Cada tipo se lee en su propia escala (mediana, títulos con votos)',fontsize=8.5,y=1.0)
fig.tight_layout(); fig.savefig(os.path.join(IMG,'informe_popularidad_mediana_por_anio.png'),dpi=200,bbox_inches='tight'); plt.close(fig)
print(y.loc[2022:2025].round(2))
