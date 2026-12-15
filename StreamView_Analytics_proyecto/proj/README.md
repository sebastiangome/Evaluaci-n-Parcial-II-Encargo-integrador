# StreamView Analytics: catálogo de películas y series

Proyecto de la asignatura **ADY1104 – Visualización de Datos** (DuocUC), Evaluación Final Transversal.
Análisis exploratorio y dashboard interactivo en Power BI sobre el catálogo de una plataforma de streaming (películas y series, datos hasta 2025).

**Integrantes:** Sebastián Gómez y Rafael Pacheco · **Docente:** Alicia Ramos · **Sección:** 001D
**Abrir el notebook en Colab:** [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sebastiangome/Evaluaci-n-Parcial-II-Encargo-integrador/blob/main/StreamView_Analytics_proyecto/proj/notebooks/EP2_Encargo_StreamView_corregido.ipynb)

> **Ubicación:** el proyecto está en `StreamView_Analytics_proyecto/proj/` (desde la raíz del repositorio). Las rutas de este README son relativas a esa carpeta.

---

## 1. Problema y alcance

StreamView Analytics administra un catálogo de **31.991 títulos** (16.000 películas y 15.991 series) y cada área trabaja con reportes propios. El proyecto responde: **¿qué contenido conviene adquirir, renovar o promocionar según el volumen, la valoración, la popularidad y la rentabilidad del catálogo?** Las recomendaciones se dirigen a Contenidos y Adquisición, Marketing y Producción.

El análisis se limita a datos de catálogo. No hay usuarios, reproducciones, suscripciones ni dispositivos, por lo que no se calculan indicadores de retención ni engagement.

## 2. Estructura de la carpeta

```
├── data/
│   ├── raw/                              CSV originales (películas y series)
│   ├── catalogo_clean_dashboard.csv      catálogo integrado: 31.991 filas × 20 columnas (fuente del dashboard)
│   ├── kpis_generales.csv                KPIs generales del notebook
│   └── retroalimentacion_resultados.csv  salida de src/analisis_retroalimentacion.py
├── notebooks/EP2_Encargo_StreamView_corregido.ipynb   calidad, limpieza, integración, KPIs, EDA y exportación
├── dashboard/                            .pbix de Power BI, StreamView_tema.json y medidas_DAX_retroalimentacion.md
├── images/                               figuras del análisis, capturas del dashboard e infografía (HTML y PNG)
├── src/                                  scripts de análisis y de figuras
├── requirements.txt                      dependencias de Python
└── README.md
```

## 3. Datos de entrada

| Archivo | Contenido | Dimensión |
|---|---|---|
| `data/raw/netflix_movies_detailed_up_to_2025.csv` | Películas | 16.000 × 18 |
| `data/raw/netflix_tv_shows_detailed_up_to_2025.csv` | Series | 16.000 × 16 (15.991 únicas tras la limpieza) |

Si los CSV no están en local (por ejemplo, al abrir el notebook en Colab), el notebook los descarga desde este repositorio.

## 4. Cómo reproducir

1. Requisitos: Python 3.9 o superior.
   ```bash
   pip install -r requirements.txt
   ```
2. Abrir `notebooks/EP2_Encargo_StreamView_corregido.ipynb` y ejecutar todas las celdas. La primera detecta si se está en Colab o en local. En Colab usar el botón de arriba; los resultados quedan en `/content/data` y `/content/images`.
3. Salidas: `data/catalogo_clean_dashboard.csv` y `data/kpis_generales.csv`.
4. Desde la carpeta del proyecto, ejecutar los scripts de apoyo:
   ```bash
   python src/analisis_retroalimentacion.py
   python src/generar_figuras_retroalimentacion.py
   python src/generar_graficos_presentacion.py
   ```
5. Abrir el `.pbix` de `dashboard/` en Power BI Desktop y, si pide ubicar el origen, apuntar a `data/catalogo_clean_dashboard.csv`. Importar `StreamView_tema.json` desde Vista > Temas.

## 5. Decisiones de datos

- **Clave de unión:** `show_id` + `type`, porque `show_id` solo no es único entre películas y series.
- **Calificación:** se calcula solo con títulos con votos (`vote_count > 0`). Para comparar películas y series se exige un mínimo de **10 votos**: lo cumplen 6.148 de 15.991 series (38,4 %) y 14.183 de 16.000 películas (88,6 %).
- **Popularidad:** es un índice relativo, no consumo, y sus escalas difieren entre series y películas; por eso no se comparan entre tipos. Se usa la mediana dentro de cada tipo entre los títulos calificados. El KPI global (22,07) se calcula sobre todos los títulos.
- **ROI** = (ingresos − presupuesto) / presupuesto. Se reporta la **mediana (0,70)** sobre las **3.540 películas** con datos financieros (22,1 %), porque la media se distorsiona por valores atípicos. Las series no tienen ROI.
- **Géneros y países:** un género principal y un país principal por título (`genero_principal`, `pais_principal`). "No especificado" no cuenta como género ni como país: 1.087 títulos sin género y 2.261 sin país.
- **Campos derivados:** `rango_calificacion`, `tipo_es` (Películas / Series), `calificado`, `tiene_datos_financieros` y `roi`.

## 6. Hallazgos principales

- **Catálogo concentrado:** Drama (8.666), Comedy (4.677) y Animation (3.111) lideran por volumen. EE. UU. aporta 8.180 títulos y Japón 2.759; hay 122 países principales.
- **Las series se valoran mejor** (con 10 o más votos): 7,29 frente a 6,35 en películas. La calificación global es 6,63.
- **Popularidad y calificación son señales distintas.** Asociación débil: en películas, Pearson 0,08 y Spearman 0,22; en series, −0,03 y 0,04.
- **Popularidad mediana por tipo:** 37,93 en series y 11,08 en películas, cada una en su propia escala (no comparables entre sí).
- **Volumen no es rentabilidad:** ROI mediano de 0,70 y 63,16 % de las películas con datos son rentables. Horror (1,81) y Animation (1,15) lideran; Drama rinde 0,27. El presupuesto mediano de Horror es 6,2 M de USD.

## 7. Dashboard (Power BI)

Tres páginas de 1920 × 1080 px:

1. **Resumen:** 5 KPIs (total de títulos, calificación, popularidad mediana, países, ROI mediano), géneros por tipo, países y calificación por año.
2. **Series vs películas:** calificación (10 o más votos) y popularidad mediana por formato, calificación por género y títulos por rango de calificación.
3. **Rentabilidad:** ROI mediano, películas con datos financieros, % de ROI positivo, y ROI y presupuesto mediano por género.

Incluye segmentaciones sincronizadas (tipo, género, país, idioma y año), botón "Limpiar filtros" y navegador de páginas con la activa resaltada. Las medidas DAX nuevas están en `dashboard/medidas_DAX_retroalimentacion.md`. Las capturas de las tres páginas están en `images/captura_dashboard_*.png`. Los 42 visuales tienen texto alternativo y orden de tabulación definidos; falta verificarlos con un lector de pantalla.

### Infografía de síntesis

`images/infografia_streamview.html` resume los hallazgos y las recomendaciones en una sola página (versiones en PNG: `infografia_streamview_claro.png` y `infografia_streamview_dark.png`).

## 8. Limitaciones

- Sin datos de usuarios ni consumo: no hay retención, engagement ni suscripciones.
- La popularidad no es comparable entre series y películas.
- 4.560 títulos (14,3 %) no tienen votos y quedan fuera de los promedios.
- El ROI existe solo para el 22,1 % de las películas; los gráficos por género consideran géneros con 30 o más películas con datos financieros (Documentary, con 22, se excluye).

## 9. Entregables

Informe ejecutivo (PDF), dashboard en Power BI (`.pbix` y capturas), infografía de síntesis (HTML y PNG), presentación ejecutiva (PowerPoint y PDF) y esta carpeta del proyecto.
