"""Cifras de la retroalimentación final (ADY1104, StreamView Analytics).
Uso: python analisis_retroalimentacion.py [ruta_csv]   (por defecto ../data/catalogo_clean_dashboard.csv)
Genera data/retroalimentacion_resultados.csv con las tablas y las imprime."""
import sys, os
import pandas as pd, numpy as np
ruta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'data', 'catalogo_clean_dashboard.csv')
d = pd.read_csv(ruta)
c = d[d.vote_count > 0].copy()                      # títulos con al menos 1 voto
UMBRAL = 10
c['pct_pop_en_tipo'] = c.groupby('tipo_es').popularity.rank(pct=True) * 100   # percentil dentro de cada tipo
filas = []
# 1. Popularidad: medianas por tipo y percentil dentro del tipo
print('== 1. Popularidad (títulos con votos)')
for t, g in c.groupby('tipo_es'):
    print(f'{t}: n={len(g)} media={g.popularity.mean():.2f} mediana={g.popularity.median():.2f} p75={g.popularity.quantile(.75):.2f}')
    filas.append(('popularidad', t, len(g), g.popularity.mean(), g.popularity.median()))
y = c[c.release_year.between(2010, 2025)].groupby(['release_year', 'tipo_es']).popularity.median().unstack()
print('Mediana de popularidad por año (2022-2025):'); print(y.loc[2022:2025].round(2))
yp = c[c.release_year.between(2010, 2025)].groupby(['release_year', 'tipo_es']).pct_pop_en_tipo.median().unstack()
print('Percentil mediano dentro del tipo (2022-2025):'); print(yp.loc[2022:2025].round(1))
# 2. Calificación con mínimo de votos
print('== 2. Calificación con vote_count >= %d' % UMBRAL)
for t, g in d.groupby('tipo_es'):
    m = g[g.vote_count >= UMBRAL]; a = g[g.vote_count > 0]
    print(f'{t}: total={len(g)} con>=1 voto={len(a)} ({len(a)/len(g)*100:.1f} %) con>={UMBRAL}={len(m)} ({len(m)/len(g)*100:.1f} %) '
          f'media={m.vote_average.mean():.2f} mediana={m.vote_average.median():.2f} | con>=1: media={a.vote_average.mean():.2f}')
    filas.append(('calificacion_min_votos', t, len(m), m.vote_average.mean(), m.vote_average.median()))
mm = d[d.vote_count >= UMBRAL]
ya = mm[mm.release_year.between(2010, 2025)].groupby(['release_year', 'tipo_es']).vote_average.mean().unstack()
print('Series > películas en %d de %d años (umbral %d votos)' % ((ya['Series'] > ya['Películas']).sum(), len(ya), UMBRAL))
# 3. Correlación
print('== 3. Correlación popularidad-calificación')
for t, g in c.groupby('tipo_es'):
    p = g.popularity.corr(g.vote_average); s = g.popularity.corr(g.vote_average, method='spearman')
    pm = g[g.vote_count >= UMBRAL]; sm = pm.popularity.corr(pm.vote_average, method='spearman')
    print(f'{t}: Pearson={p:.3f} Spearman={s:.3f} | con >={UMBRAL} votos: Spearman={sm:.3f} (n={len(pm)})')
    filas.append(('correlacion', t, len(g), p, s))
pd.DataFrame(filas, columns=['analisis', 'tipo', 'n', 'valor_1', 'valor_2']).to_csv(
    os.path.join(os.path.dirname(os.path.abspath(ruta)), 'retroalimentacion_resultados.csv'), index=False)
