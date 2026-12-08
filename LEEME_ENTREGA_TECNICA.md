# ECV 2025 — Cierre técnico de la Parte 3

Este documento sustituye las instrucciones de preparación inicial del paquete técnico. El ETL, el modelo dimensional, el PBIX, los anexos A–D y la evidencia de validación están publicados. El [informe final integrado](docs/parte3/ECV2025_Parte3_Informe_Final.pdf) está publicado y ha sido revisado frente a los requisitos de la entrega.
## 1. Entregables

| Producto | Ubicación |
| --- | --- |
| ETL reproducible | [codigo/parte3/](codigo/parte3/) y [run/generar_parte3.R](run/generar_parte3.R) |
| Modelo definitivo de R | [modelo/](modelo/) |
| Power BI con datos importados | [ECV2025_Parte3_Final.pbix](powerbi/ECV2025_Parte3_Final.pbix) |
| Código DAX y Power Query | [powerbi/](powerbi/) |
| Anexos definitivos y recursos | [docs/parte3/anexos_finales/](docs/parte3/anexos_finales/) |
| Evidencia complementaria | [docs/parte3/evidencia/](docs/parte3/evidencia/) |

La carpeta `modelo preliminar/` se conserva como antecedente histórico. Usar exclusivamente `modelo/` para una nueva importación del tablero. Las guías y matrices de referencia iniciales permanecen disponibles para preservar la trazabilidad.

## 2. Reproducir el modelo y las validaciones en R

Desde la raíz del repositorio, con R y `survey` instalados:

```bash
Rscript --vanilla -e "source('run/generar_parte3.R', encoding='UTF-8'); source('run/verificar_referencias_condicionadas.R', encoding='UTF-8')"
```

Alternativamente, ejecutar el [workflow de la Parte 3](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/modelo-parte3.yml) en `main`. La [ejecución #5](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/runs/47973965613) del commit `f4fe289` finalizó correctamente. Los artefactos `modelo-ecv-2025-parte3` y `evidencia-ecv-2025-parte3` tienen una retención de 30 días; las tablas dimensionales y las evidencias finales están conservadas en el repositorio.

## 3. Power BI: abrir, actualizar y validar

1. Descargar `powerbi/ECV2025_Parte3_Final.pbix` y abrirlo en Power BI Desktop. El modelo ya contiene los datos importados, seis relaciones y un catálogo de 40 medidas DAX.
2. No actualizar las fuentes si solo se desea consultar el tablero. Para reconstruir la importación, consultar la [guía de implementación](docs/parte3/guia_implementacion_powerbi.md) y las [consultas M](powerbi/consultas_powerquery.md), apuntando `RutaModelo` a la carpeta definitiva `modelo/`.
3. Para repetir las comprobaciones DAX, ejecutar [validar_medidas.dax](powerbi/validar_medidas.dax) en una consulta nueva sobre el modelo persistido. Exportar las 251 filas con `Caso` y `Valor_PowerBI`. No sustituir valores `BLANK` esperados por cero.
4. Ejecutar el comparador, desde la raíz, con Python 3. Para repetirlo sobre los resultados ya entregados:

```bash
python run/validar_powerbi.py docs/parte3/evidencia/Validacion_251_original.csv
```

El comparador escribe por defecto `docs/parte3/anexo_B_validacion_completado.csv`. Los resultados finales conservados están en `docs/parte3/evidencia/anexo_B_validacion_completado.csv`. No es necesario instalar dependencias de Python. No modificar la matriz original para hacer coincidir los resultados.

| Validación | Resultado | Evidencia |
| --- | ---: | --- |
| Controles registrados de ETL | 26/26 | [CSV](modelo/evidencia/Validacion_Modelo_CSV.csv) |
| Resultados exportados de Power BI | 251/251 | [CSV](docs/parte3/evidencia/anexo_B_validacion_completado.csv) |
| Medias ponderadas condicionadas con `survey::svyby` | 12/12 | [CSV](modelo/evidencia/Referencias_Condicionadas_R.csv) |
| Comparación directa de medias condicionadas con Power BI | 12/12 | [CSV](docs/parte3/evidencia/medias_condicionadas_svyby_vs_PowerBI.csv) |

La auditoría contrastó la estructura del PBIX, sus consultas guardadas, las capturas y los resultados exportados. No volvió a ejecutar el motor de Power BI Desktop. El hash del ZIP compartido del modelo no coincide con el digest del artefacto remoto; las cifras fueron verificadas, pero no se certifica la identidad binaria del ZIP.

Los cuatro apartados del tablero son Panorama, Contexto familiar, Robustez y Decisión. Los filtros se utilizan para exploración descriptiva. Los gráficos fijos de intervalos en Contexto familiar y Robustez proceden de R; no se recalculan con los filtros. En Decisión, los intervalos se presentan como texto fijo. La validación de concordancia no demuestra causalidad.

## 4. Integración de los anexos en Overleaf

Descargar los cuatro archivos `.tex` de [anexos_finales/](docs/parte3/anexos_finales/) y su carpeta `capturas/`. Copiarlos al mismo nivel que `main.tex` en el proyecto de Overleaf, conservando exactamente los nombres de las imágenes. Incluir en el preámbulo los paquetes necesarios, sin duplicarlos si ya existen:

```latex
\usepackage{graphicx,longtable,booktabs,array,pdflscape,caption}
```

Después del cuerpo del informe:

```latex
\input{anexo_a.tex}
\input{anexo_b.tex}
\input{anexo_c.tex}
\input{anexo_d.tex}
```

- A: descripción del modelo implementado, relaciones, grano, llaves y procedencia.
- B: validación resumida y referencias de la evidencia complementaria.
- C: diccionario de las 40 medidas y vinculación con las páginas reales.
- D: guion de visualizaciones y capturas del tablero.

Las matrices CSV son evidencia complementaria y no necesitan cargarse en Overleaf para compilar los anexos. El cuerpo principal debe respetar el límite de tres páginas (sin contar portada ni anexos), máximo tres figuras, tamaño carta, fuente de 11 puntos, interlineado sencillo y márgenes de 2,5 cm. Revisar la compilación del documento integrado y la coherencia de las referencias a las visualizaciones antes de la entrega.

## 5. Cierre de responsabilidades

El responsable del ETL conserva el código y las evidencias reproducibles y los anexos A–C. El responsable de Power BI conserva el PBIX y el Anexo D. El responsable del informe integra los cuatro anexos y el cuerpo principal en un único PDF. El documento integrado ha sido revisado y publicado, completando los entregables técnicos y documentales del proyecto. La referencia vigente de los archivos es el [README principal](README.md).
