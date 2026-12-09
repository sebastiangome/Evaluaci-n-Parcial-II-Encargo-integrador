# Medidas DAX propuestas (agregar en Power BI Desktop)

El archivo `.pbix` no incluye estas medidas: el modelo de datos es binario y no se puede editar fuera de Power BI Desktop. Para agregarlas: Modelado > Nueva medida, en la tabla `catalogo_clean_dashboard`. Ajustar el nombre de la columna de popularidad si el modelo la tiene con otro tipo de dato (la medida actual `Popularidad` convierte el texto con `VALUE(SUBSTITUTE(...))`).

```DAX
Series con 10 o más votos =
CALCULATE ( COUNTROWS ( catalogo_clean_dashboard ),
    catalogo_clean_dashboard[tipo_es] = "Series",
    catalogo_clean_dashboard[vote_count] >= 10 )

Calificación promedio con 10 o más votos (0 a 10) =
CALCULATE ( AVERAGE ( catalogo_clean_dashboard[vote_average] ),
    catalogo_clean_dashboard[vote_count] >= 10 )

Popularidad mediana (índice, dentro del tipo) =
MEDIANX (
    FILTER ( catalogo_clean_dashboard, catalogo_clean_dashboard[vote_count] > 0 ),
    VALUE ( SUBSTITUTE ( catalogo_clean_dashboard[popularity], ".", "," ) ) )
```

Uso sugerido: reemplazar en las tarjetas de la página Series vs películas la popularidad promedio por la mediana (cada tarjeta filtrada por tipo) y agregar una tarjeta con "Series con 10 o más votos" (esperado: 6.148). Valores de control: calificación con 10 o más votos 7,29 en series y 6,35 en películas; mediana de popularidad 37,93 en series y 11,08 en películas.
