# StreamView Analytics – Catálogo de Películas y Series

Proyecto de la asignatura **ADY1104 – Visualización de Datos** (DuocUC).
Análisis exploratorio y dashboard interactivo del catálogo de contenidos de una plataforma de streaming (películas y series, datos hasta 2025).

**Integrantes:** Sebastián Gómez, Rafael Pacheco
**Docente:** Alicia Ramos
**Ejecutar en Google Colab:** [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sebastiangome/Evaluaci-n-Parcial-II-Encargo-integrador/blob/main/StreamView_Analytics_proyecto/proj/notebooks/EP2_Encargo_StreamView_corregido.ipynb)
**Dashboard (Power BI):** `dashboard/StreamView_Dashboard_EP5_v4.pbix` (prototipo previo en Looker Studio)

---

## 1. Objetivo

Entender cómo está compuesto el catálogo (volumen, géneros, países, idiomas), cómo se valora (calificación y popularidad) y qué películas resultan rentables (ROI), para entregar recomendaciones a las áreas de **Contenido, Marketing y Producción**.

**Alcance:** el análisis se limita a datos de catálogo. No se dispone de usuarios, reproducciones, suscripciones ni dispositivos, por lo que **no se calculan KPIs de retención ni engagement**.

## 2. Estructura del proyecto

```
├── data/
│   ├── raw/       # CSV originales (movies y tv_shows)
│   ├── catalogo_clean_dashboard.csv
│   └── kpis_generales.csv
├── notebooks/     # EP2_Encargo_StreamView_corregido.ipynb (calidad, limpieza, KPIs, EDA, exportación)
├── dashboard/     # StreamView_Dashboard_EP5_v4.pbix (Power BI), StreamView_tema.json y medidas_DAX_retroalimentacion.md
├── images/        # Gráficos del análisis exploratorio (las capturas del dashboard están en ../2_Dashboard)
├── src/           # generar_graficos_presentacion.py, generar_figuras_retroalimentacion.py y analisis_retroalimentacion.py
└── README.md
```

## 3. Datos de entrada

| Archivo | Contenido | Dimensión |
|---|---|---|
| `netflix_movies_detailed_up_to_2025.csv` | Películas | 16.000 × 18 |
| `netflix_tv_shows_detailed_up_to_2025.csv` | Series | 16.000 × 16 |

Ambos archivos están en `data/raw/`. Si no se encuentran localmente (por ejemplo, al abrir el notebook en Colab desde GitHub), el notebook los **descarga automáticamente** desde este repositorio.

## 4. Cómo reproducir

1. Requisitos: Python 3.9+ con `pandas`, `numpy`, `matplotlib`, `seaborn` y `jupyter`.
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
   ```
2. Abrir `notebooks/EP2_Encargo_StreamView_corregido.ipynb` y ejecutar todas las celdas. La primera celda de configuración detecta si se está en Colab o en local y descarga los CSV si faltan.
3. **En Colab:** usar el botón "Abrir en Colab" de arriba y ejecutar todo; no hay que subir archivos. Los resultados quedan en `/content/data` y `/content/images` (descargarlos desde el panel de archivos).
4. Salidas generadas:
   - `data/catalogo_clean_dashboard.csv` → 31.991 filas × 20 columnas (fuente del dashboard).
   - `data/kpis_generales.csv` → KPIs generales.
5. Abrir `dashboard/StreamView_Dashboard_EP5_v4.pbix` en Power BI Desktop y, si pide ubicar el origen, apuntar a `data/catalogo_clean_dashboard.csv`. Importar `StreamView_tema.json` desde Vista > Temas.

## 5. Contenido del notebook

1. **Carga** de las dos fuentes.
2. **Calidad de datos:** nulos, duplicados, `show_id` no es clave global, coherencia entre `rating` y `vote_average`, tipo/duración, coherencia de presupuesto e ingresos.
3. **Limpieza e integración:** unión de películas y series, homologación de géneros y países.
4. **KPIs.**
5. **EDA:** composición del catálogo, popularidad y calificación, evolución temporal, rentabilidad.
6. **Exportación** de los datos para el dashboard.

## 6. Decisiones de datos relevantes

- **Clave de unión:** `show_id` + `type` (el `show_id` solo no es único entre películas y series).
- **Calificación:** el dashboard usa títulos calificados (`vote_count > 0`); el informe lo contrasta con un mínimo de 10 votos (6.148 de 15.991 series, 38,4 %; calificación 7,29 en series y 6,35 en películas). Quedan sin calificar el 22,9 % de las series y el 5,6 % de las películas.
- **ROI** = (ingresos − presupuesto) / presupuesto. Se reporta la **mediana (0,70)** sobre las **3.540 películas** con datos financieros; la media (~780) se distorsiona por valores atípicos. Las series no tienen presupuesto ni ingresos, por lo que no tienen ROI.
- **Géneros** homologados entre películas y series. Documentary se excluye del análisis de ROI por tamaño muestral insuficiente (n = 22).
- **Países:** abreviaturas para legibilidad (USA, UK, S. Korea, UAE, etc.); "No especificado" no cuenta como país.
- **Campos derivados:** `rango_calificacion` (rangos 0–2, 2–4, 4–5, 5–6, 6–7, 7–8, 8–9, 9–10), `tipo_es` (Películas / Series), `calificado`, `tiene_datos_financieros`, `roi`.

## 7. Dashboard (Power BI)

Tres páginas (lienzo Full HD 1920 × 1080):

1. **Resumen:** 5 KPIs (total de títulos, calificación, popularidad, países, ROI mediano), géneros por tipo, países y calificación por año.
2. **Series vs películas:** KPIs de calificación y popularidad por formato, calificación por género y distribución por rango de calificación.
3. **Rentabilidad:** ROI mediano, películas con datos financieros, % de ROI positivo, y ROI y presupuesto mediano por género.

Incluye segmentaciones sincronizadas (tipo, género, país, idioma, año de estreno), botón "Limpiar filtros" y navegador de páginas. Las recomendaciones por área están en el informe ejecutivo (sección 10) y en la presentación.

## 8. Hallazgos principales

- Catálogo equilibrado: **16.000 películas y 15.991 series** (31.991 títulos); 122 países productores principales (147 si se cuentan todos los países listados por título).
- Calificación promedio (títulos calificados): **6,63** global; **series 7,02 vs películas 6,31** (con `vote_count > 0`); con 10 o más votos, **series 7,29 vs películas 6,35** (6.148 de 15.991 series, 38,4 %).
- Popularidad y calificación tienen una asociación débil en películas (Pearson 0,08; Spearman 0,22) y en series (−0,03 y 0,04).
- Popularidad: no se compara entre tipos (escalas distintas). Medianas por tipo: series 37,9 y películas 11,1; en 2024 las medianas son 33,4 (series) y 28,7 (películas), y en 2025, 21,0 y 15,7.
- **ROI mediano de películas: 0,70** (63,16 % de las películas con datos es rentable). Horror (1,81) y Animation (1,15) lideran el retorno; Terror destaca por su baja inversión (presupuesto mediano ≈ 6,2 M frente a 32–59 M en Acción, Aventura y Fantasía).

## 9. Limitaciones

- Sin datos de usuarios ni consumo: no hay KPIs de retención, engagement ni suscripciones.
- La popularidad no es directamente comparable entre series y películas (hipótesis: depende de la fecha de estreno).
- Porcentaje relevante de títulos sin calificación; el ROI solo existe para películas con presupuesto e ingresos informados.
- Muestras pequeñas en algunos géneros al analizar ROI: los gráficos de ROI por género consideran géneros con 30 o más películas con datos financieros.

## 10. Entregables del proyecto

Informe ejecutivo (PDF), dashboard en Power BI (.pbix), presentación, infografía y esta carpeta de proyecto.


## 8. Ajustes de la retroalimentación final

- **Popularidad:** series y películas tienen escalas distintas; se comparan medianas por separado (37,93 en series y 11,08 en películas) y percentiles dentro de cada tipo, no entre tipos.
- **Mínimo de votos:** `src/analisis_retroalimentacion.py` calcula cuántos títulos cumplen `vote_count >= 10` y la calificación resultante.
- **Correlación:** Pearson 0,08 y Spearman 0,22 en películas (−0,03 y 0,04 en series): asociación débil.
- **Dashboard:** el `.pbix` v4 tiene tres páginas, texto alternativo en todos los visuales, orden de tabulación y nombres de tarjeta con unidad. Las medidas con mínimo de votos y mediana se documentan en `dashboard/medidas_DAX_retroalimentacion.md`.
- **Ejecución:** `python src/analisis_retroalimentacion.py` y `python src/generar_figuras_retroalimentacion.py` desde la carpeta del proyecto.
