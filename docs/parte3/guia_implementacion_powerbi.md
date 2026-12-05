# Guía de implementación — ECV 2025, Parte 3

## 0. Fuente y responsabilidades

Usar exclusivamente el modelo definitivo de R del [workflow #1](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/runs/47457799568), commit `0d9f7b04d8d958a2979d0e1aec21f6aee08a76e3`, o una ejecución posterior validada. Los archivos compartidos de ese modelo y evidencia son la base de este paquete. No sustituirlos por `modelo preliminar/` del repositorio. El artefacto caduca según la política de retención; puede regenerarse ejecutando el workflow. No se necesita ejecutar R para cargar los CSV ya producidos. Persona 1 entrega contrato, medidas y referencias; Persona 2 implementa el PBIX y devuelve los resultados; Persona 3 integra narrativa y anexos. Las preguntas, medidas, diseño y mensajes se acuerdan y validan en equipo.

## 1. Cargar las tablas (Power BI Desktop, Windows)

1. Extraer `modelo-ecv-2025-parte3.zip` en una carpeta local fija. Debe contener `hechos/`, `dimensiones/` y `evidencia/` directamente. Abrir Power BI Desktop y guardar un PBIX nuevo en modo importación.
2. Inicio > Transformar datos. En Power Query, administrar parámetros > nuevo: `RutaModelo`, tipo Texto, valor la ruta absoluta de la carpeta extraída, por ejemplo `C:\ECV2025\modelo`.
3. Usar `powerbi/consultas_powerquery.md`: crear la función `fxLeerCSV` en una consulta en blanco mediante Editor avanzado; deshabilitar su carga. Después crear las 13 consultas en blanco con sus nombres exactos, pegar cada bloque M y habilitar su carga. Alternativamente, importar los 13 CSV manualmente y parametrizar cada origen.
4. CSV UTF-8, delimitador coma, punto decimal. La función M conserva los nulos y utiliza en-US para números; las 75 Y no comparables no son cero. FEX_C y estimaciones son números decimales, no moneda ni entero. IDs, n, edades y grados son enteros; `gl` de Welch es decimal. El valor p requiere precisión decimal, no moneda. Las categorías son texto. No cargar los dos CSV de control como tablas analíticas.
5. Cerrar y aplicar. Contrastar las filas con el Anexo A: 7.792 hechos, 13 filas en total de las seis dimensiones, 34 filas en las seis tablas de evidencia (3+3+12+4+4+8; no incluir controles). Comprobar que el modelo no ha generado errores de tipos ni sustituciones de nulos.

## 2. Relaciones y tabla de medidas

En vista Modelo, eliminar relaciones automáticas incorrectas. Crear seis relaciones activas 1:* de cada dimensión a `Fact_Adolescentes`, usando la misma columna de ambos lados: `Suficiencia_ID`, `Ocupacion_ID`, `Composicion_ID`, `Edad_ID`, `Asistencia_ID`, `Validez_ID`. Dirección de filtro única, de dimensión a hecho. No relacionar las tablas de evidencia entre sí ni con la estrella. No hay relaciones para `Medidas`.

Ordenar categorías económicas por Suficiencia_ID, ocupación por Ocupacion_ID, composición por Composicion_ID. Ocultar IDs técnicos y columnas cuantitativas que no deban arrastrarse como agregaciones implícitas; dejar Y disponible como eje sin resumir, y los campos de etiqueta de evidencia disponibles para ejes/filtros. Crear una tabla de medidas con Inicio > Introducir datos: una columna auxiliar con una fila (p. ej. Aux=1), nombre exacto `Medidas`; cargar y ocultar la columna auxiliar.

## 3. Incorporar las medidas

- Opción rápida: abrir Vista de consulta DAX, pegar `powerbi/definir_medidas_consulta.dax`, ejecutar. Usar **Actualizar modelo con cambios** (Update model with changes) para persistir las medidas. Comprobar que las 40 medidas aparecen en la tabla Medidas. Ejecutar el archivo de validación en una consulta nueva para evitar evaluar definiciones temporales en vez del modelo guardado. No guardar sobre medidas modificadas sin revisar.
- Alternativa compatible: crear una medida por bloque de `powerbi/medidas.dax`, en orden, mediante Nueva medida en la tabla Medidas. No pegar el archivo entero en una única medida. Las fórmulas usan separadores DAX estándar (coma); revisar la configuración regional de DAX si el editor exige punto y coma.
- Aplicar los formatos del Anexo C (porcentajes sobre valores 0–1; conteos enteros; población expandida con 2 decimales para auditoría, no es conteo observado; medias y brechas 3–4 decimales; valores p científicos).
- Las 40 medidas son un catálogo propuesto, incluidas bases internas. Conservar las efectivamente necesarias y documentar cualquier nueva medida. Para la validación inicial, conservar las 40. No modificar denominadores sin acordarlo con Persona 1.

## 4. Validar antes de diseñar

1. Ejecutar `powerbi/validar_medidas.dax` en una consulta DAX nueva, sin `DEFINE MEASURE`. Devuelve 251 filas con `Caso` y `Valor_PowerBI`. Los valores se devuelven como texto científico invariante para evitar redondeos de presentación; `BLANK` es un resultado esperado en determinados casos, distinto de cero. Copiar la cuadrícula completa con encabezados a CSV o TSV UTF-8; conservar ambos campos y todos los IDs. Guardar `resultado_powerbi.csv` (o .tsv).
2. En una terminal, desde la raíz del repositorio, ejecutar `python run/validar_powerbi.py resultado_powerbi.csv`. Genera `docs/parte3/anexo_B_validacion_completado.csv`; todos los casos deben resultar OK. Si hay ERROR, remitir resultados a Persona 1; no ajustar referencias para hacer pasar pruebas. El verificador utiliza Python estándar, sin instalar bibliotecas. Si no disponen de Python, entregar el archivo de resultados a Persona 1.
3. Los casos de medias ponderadas por X y Z adicionales no estaban publicados como medias de celda ponderadas en Parte 2: se calcularon desde el hecho definitivo generado por R. Se etiquetan como derivaciones, no como referencias publicadas. Para contrastarlas con el objeto de encuesta original, ejecutar `Rscript --vanilla run/verificar_referencias_condicionadas.R` desde la raíz; reconstruye el análisis si es necesario y genera `modelo/evidencia/Referencias_Condicionadas_R.csv`. La ejecución de esta comprobación adicional está pendiente.
4. Guardar una captura de la vista Modelo y el resultado de validación. El Anexo B final debe sintetizar los indicadores exigidos por la rúbrica; conservar la matriz completa como evidencia reproducible en GitHub. No confundir controles CSV aprobados en R con pruebas DAX.

## 5. Construir el tablero (guion preliminar, no decisión definitiva)

| Página | Pregunta / visuales | Campos y medidas sugeridos |
|---|---|---|
| P1 Contexto | ¿Quién integra el diagnóstico? Tarjetas y composición económica | Adolescentes seleccionados/validos/excluidos; Poblacion expandida seleccionada/valida; eje Dim_Suficiencia[Categoria], Adolescentes validos y Participacion muestral por X o Participacion expandida por X (etiquetar la diferencia) |
| P2 Brecha económica | ¿Cuánto difiere el rezago medio? Medias, distribución e incertidumbre | Descriptivo: Dim_Suficiencia[Categoria] con Rezago medio ponderado; Fact_Adolescentes[Y] como eje sin resumir, Dim_Suficiencia[Categoria] como leyenda y Distribucion ponderada Y; brecha dinámica. Inferencial fijo: Fact_MediasInferenciales[grupo] con Media R Estimacion, LI95, LS95, n; Fact_Contrastes[comparacion] con Contraste R Estimacion/LI95/LS95, n dominio (ID 1 para principal) |
| P3 Contexto familiar | ¿Qué añade el contexto familiar? Medias E[Y\|X,Z], brechas e interacciones | Descriptivo: X por Z1 o Z2, Rezago medio ponderado y Adolescentes validos. Inferencial fijo: Fact_Interacciones[grupo], [variable], [resultado], [contraste] (elegir Y, Z y tipo para aislar filas), Interaccion R Estimacion/LI95/LS95/p/p Holm, n subgrupo brecha R o n dominio según tipo; Fact_AporteFamiliar y Fact_BrechasAjustadas con las medidas correspondientes |
| P4 Síntesis | ¿Qué se conserva y qué no está demostrado? Sensibilidad y recomendación | Fact_Contrastes, IDs 1 y 3, misma orientación; Contraste R Estimacion/LI95/LS95, línea de referencia 0,5 explícitamente no institucional; textos validados por el equipo |

Para cualquier gráfico inferencial, utilizar etiquetas de su propia tabla (no de las dimensiones descriptivas). La medida solo devuelve un resultado si hay una única Estimacion_ID por punto. Los totales de estimaciones no son sumables. En P3 las filas de interacciones directas se diferencian de brechas de subgrupo y de coeficientes aditivos; no presentar los 7.451 como n de cada subgrupo. No comparar significancias individuales para inferir heterogeneidad. Mantener tamaños de celda en etiquetas o tooltips; acordar si se aplicará un umbral de advertencia para celdas pequeñas (no sustituye IC ni es criterio institucional).

## 6. Interacciones y control de incertidumbre

Separar claramente **exploración descriptiva** e **inferencia del dominio original**. Segmentar edad, ocupación, composición y asistencia solo en los objetos descriptivos pertinentes. Evitar filtros de página/informe de la estrella sobre objetos inferenciales; usar Editar interacciones para que los segmentadores descriptivos no afecten dichos objetos. El guard `Dominio inferencial fijo` devuelve 0 cuando el hecho recibe filtros; en ese caso todas las medidas inferenciales devuelven BLANK. No interpretar un BLANK como cero. Si se decide que el objeto fijo no reciba el filtro, mostrar rótulo permanente «Dominio original, sin filtros descriptivos». Usar filtros de visual propios de las tablas de evidencia para seleccionar el estimando. No reutilizar IC nacionales para edades/otras poblaciones. No sincronizar segmentadores de la estrella a páginas de inferencia fija. Verificar manualmente estas interacciones en el PBIX; la consulta DAX verifica lógica, no configuración visual.

Las medidas de brecha eliminan solamente el filtro de la dimensión de suficiencia para comparar siempre X=1 contra X=2; conservan los demás filtros. No usar un segmentador X en una página donde parezca modificar esa brecha. No filtrar validez en tarjetas que deben mostrar seleccionados/excluidos. Usar gráficos con base cero si barras, intervalos con puntos y barras de error, colores consistentes, fuente DANE ECV 2025 y unidades. La tercera categoría es descriptiva; no entra en los contrastes principales.

## 7. Entregar y cerrar

Guardar `ECV2025_Parte3.pbix` con datos importados, cerrar y reabrir con la carpeta CSV temporalmente renombrada (sin actualizar datos). Confirmar que los visuales abren y responden; restaurar ruta para futuras actualizaciones. Entregar PBIX, captura del modelo, exportación de validación, capturas de páginas y Anexo D. Persona 1 verifica resultados y completa A–C; Persona 3 integra el PDF. Ajustar títulos, preguntas y uso de medidas según la implementación real. No publicar enlaces de fuentes privadas ni identificadores originales.

Referencias de software: [Vista de consulta DAX](https://learn.microsoft.com/es-es/power-bi/transform-model/dax-query-view), [Parámetros Power Query](https://learn.microsoft.com/power-query/power-query-query-parameters), [Tipos con cultura en M](https://learn.microsoft.com/es-es/powerquery-m/table-transformcolumntypes).
