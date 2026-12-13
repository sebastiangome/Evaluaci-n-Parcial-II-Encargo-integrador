import os
import pandas as pd
import matplotlib.pyplot as plt

# Directorio de imágenes relativo
os.makedirs('../images', exist_ok=True)

# Paleta y estilo visual oscuro para presentación
BG, TX, GR, RED, BL = '#0B1220', '#E8ECF4', '#2A3550', '#F0434B', '#4DA3FF'
plt.rcParams.update({'text.color': TX, 'axes.labelcolor': TX, 'xtick.color': TX, 'ytick.color': TX})
coma = lambda v: f"{v:.2f}".replace('.', ',')

def base(w, h):
    f, a = plt.subplots(figsize=(w, h), dpi=160)
    f.patch.set_facecolor(BG)
    a.set_facecolor(BG)
    for s in ['top', 'right']:
        a.spines[s].set_visible(False)
    for s in ['left', 'bottom']:
        a.spines[s].set_color(GR)
    return f, a

# Cargar catálogo limpio
csv_path = '../data/catalogo_clean_dashboard.csv'
if not os.path.exists(csv_path):
    csv_path = 'data/catalogo_clean_dashboard.csv'

df = pd.read_csv(csv_path)
UMBRAL_VOTOS = 10   # mismo umbral que el informe y el dashboard

# Gráfico 1: Calificación promedio por año (títulos con 10 o más votos)
r = df[(df.vote_count >= UMBRAL_VOTOS) & df.release_year.between(2010, 2025)]
p = r.pivot_table(index='release_year', columns='type', values='vote_average', aggfunc='mean')
f, a = base(10, 5)
a.grid(axis='y', color=GR, lw=.6)
a.set_axisbelow(True)
a.plot(p.index, p['TV Show'], color=BL, lw=3, marker='o', label='Series')
a.plot(p.index, p['Movie'], color=RED, lw=3, marker='o', label='Películas')
a.set_xticks(p.index)
a.tick_params(axis='x', labelsize=9)
a.set_ylabel('Calificación promedio (0 a 10)')
a.set_title('Calificación promedio por año de estreno (10 o más votos)', loc='left', fontsize=15, fontweight='bold', pad=14)
a.set_ylim(5.5, 8)
a.legend(frameon=False, fontsize=11)
f.tight_layout()
img_out = '../images/h1_calificacion_por_anio.png' if os.path.exists('../images') else 'images/h1_calificacion_por_anio.png'
f.savefig(img_out, facecolor=BG)
plt.close(f)
print(f"Generado: {img_out}")

# Gráfico 2: Popularidad mediana por año, un panel por tipo (escalas distintas: no se comparan entre sí)
rp = df[(df.vote_count > 0) & df.release_year.between(2010, 2025)]
pp = rp.pivot_table(index='release_year', columns='type', values='popularity', aggfunc='median')
f, ejes = plt.subplots(1, 2, figsize=(10, 4.6), dpi=160)
f.patch.set_facecolor(BG)
for a, (tipo, nombre, color) in zip(ejes, [('Movie', 'Películas', RED), ('TV Show', 'Series', BL)]):
    a.set_facecolor(BG)
    for s_ in ['top', 'right']:
        a.spines[s_].set_visible(False)
    for s_ in ['left', 'bottom']:
        a.spines[s_].set_color(GR)
    a.grid(axis='y', color=GR, lw=.6)
    a.set_axisbelow(True)
    a.plot(pp.index, pp[tipo], color=color, lw=3, marker='o')
    a.set_title(nombre, loc='left', fontsize=13, fontweight='bold')
    a.set_xticks(range(2010, 2026, 5))
    a.set_ylim(0, pp[tipo].max() * 1.15)
    a.set_xlabel('Año de estreno')
ejes[0].set_ylabel('Popularidad mediana (índice)')
f.suptitle('Popularidad mediana por año: cada tipo se lee en su propia escala (títulos con votos)',
           x=0.01, ha='left', fontsize=12, fontweight='bold')
f.tight_layout()
img_out = '../images/h1_popularidad_por_anio.png' if os.path.exists('../images') else 'images/h1_popularidad_por_anio.png'
f.savefig(img_out, facecolor=BG)
plt.close(f)
print(f"Generado: {img_out}")

# Gráfico 3: ROI mediano por género
fin = df[df.tiene_datos_financieros.astype(str).isin(['True', '1', 'Sí', 'True'])]
g = fin.groupby('genero_principal').roi.agg(['median', 'count'])
MIN_PELIS_ROI = 30  # mínimo de películas con datos financieros por género (igual que el informe)
g = g[g['count'] >= MIN_PELIS_ROI].sort_values('median')

f, a = base(10, 6)
a.grid(axis='x', color=GR, lw=.6)
a.set_axisbelow(True)
b = a.barh(
    [f"{i} (n={int(n)})" for i, n in zip(g.index, g['count'])],
    g['median'],
    color=[RED if i in ('Horror', 'Animation') else '#5B6B8C' for i in g.index]
)

for rect, v in zip(b, g['median']):
    a.text(max(v, 0) + .03, rect.get_y() + rect.get_height() / 2, coma(v), va='center', fontsize=10, fontweight='bold')

roi_global = fin.roi.median()
a.axvline(roi_global, color=TX, ls='--', lw=1, label=f'Mediana global ({coma(roi_global)})')
a.legend(frameon=False)
a.set_xlabel('ROI mediano')
a.set_title('ROI mediano por género · películas con datos financieros', loc='left', fontsize=14, fontweight='bold', pad=14)
f.tight_layout()
roi_out = '../images/h2_roi_por_genero.png' if os.path.exists('../images') else 'images/h2_roi_por_genero.png'
f.savefig(roi_out, facecolor=BG)
plt.close(f)
print(f"Generado: {roi_out}")

print("¡Todos los gráficos fueron generados con éxito!")
