# Contrato preliminar del modelo dimensional — Parte 3

## Alcance

Fuente canónica: `main` de `hernanchoporras-afk/evd-ecv2025` (Parte 2, commit consultado `fc32c3692d545f4aa19f374caf1dcd5fabc4fe8d`). La ejecución de `run/generar_parte3.R` reutiliza el pipeline original sin editarlo. Las tablas de `modelo_preliminar/` se reconstruyeron independientemente en Python desde `Respaldo 1 ECV.zip` y `evidencia-ecv-2025 (3).zip`; no son aún la salida de R sobre el repositorio definitivo. El CSV `validacion_preliminar_python.csv` contiene 34 controles. La identidad de los microdatos del respaldo y los de `main` no está certificada por hashes.

## Grano y relaciones

Una fila de `Fact_Adolescentes` representa un adolescente de 15 o 16 años identificado por la ECV 2025, incluyendo los 75 registros sin Y comparable. `Adolescente_ID` es un identificador técnico local a una generación; no permite enlazar con fuentes externas. Las llaves originales se emplean exclusivamente en R para validar las uniones. Estrato y segmento permanecen en R, donde se calcula la inferencia. FEX_C procede del módulo de diseño muestral. El archivo de hechos conserva 7.792 filas.

| Dimensión | PK = FK en Fact_Adolescentes | Atributo | Filas |
|---|---|---|---:|
| Dim_Suficiencia | Suficiencia_ID | Categoria | 3 |
| Dim_Ocupacion_Jefe | Ocupacion_ID | Categoria | 2 |
| Dim_Composicion | Composicion_ID | Categoria | 2 |
| Dim_Adolescente | Edad_ID | Edad | 2 |
| Dim_Asistencia | Asistencia_ID | Categoria | 2 |
| Dim_Validez | Validez_ID | Estado | 2 |

Relaciones activas 1:N, unidireccionales desde cada dimensión a la tabla de hechos. No relacionar tablas de hechos entre sí. No habilitar detección automática de relaciones sin comprobarlas.

## Tipos de datos y reglas de carga

CSV UTF-8, delimitador coma, punto decimal. En Power Query, usar configuración regional `English (United States)` para interpretar números y después formatearlos según español (Colombia). Llaves, Edad, Y, Y_alt y Grados_Aprobados: número entero. FEX_C, medias, errores estándar, intervalos, coeficientes y valores p: número decimal (no entero ni moneda de precisión fija). Los 75 casos sin rezago conservan valores nulos, no cero. Campos de categoría: texto. El identificador de validez 1 significa calculable; 2, no comparable. Los pesos se suman solo sobre la población que define cada medida. No sumar Y ni FEX_C automáticamente en visuales; usar medidas explícitas.

## Evidencia inferencial (grano distinto)

| Tabla | Grano | Filas |
|---|---|---:|
| Fact_MediasInferenciales | Media de Y por categoría X | 3 |
| Fact_Contrastes | Contraste y especificación | 3 |
| Fact_Interacciones | Indicador Y/Y_alt, dimensión Z, contraste y grupo | 12 |
| Fact_BrechasAjustadas | Indicador y modelo aditivo | 4 |
| Fact_AporteFamiliar | Indicador y coeficiente familiar ajustado | 4 |
| Fact_TamanosCeldas | Dimensión Z, categoría X y grupo Z | 8 |

En esta primera versión, estas tablas de evidencia son independientes de la estrella descriptiva. Cada estimación tiene un `Estimacion_ID` único dentro de su tabla. Seleccionar la fila específica en el visual o con medida explícita; nunca sumar medias, errores, coeficientes o límites de confianza. El `n_dominio` de los modelos familiares corresponde a 7.451 observaciones del modelo completo, no al tamaño del subgrupo. Para tamaños de subgrupo consultar Fact_TamanosCeldas y sumar únicamente las dos categorías económicas del contraste para ese Z y grupo.

Los gráficos inferenciales deben conservar el dominio original: no permitir que filtros de edad, asistencia u otras selecciones ajenas a la estimación les asignen intervalos incorrectos. Los filtros descriptivos sí deben actualizar los conteos y medias del hecho principal. Se requiere verificar esta configuración en Power BI Desktop.

`Validacion_Modelo_CSV.csv` se genera al ejecutar R y compara el CSV exportado con las salidas de R; todavía no es el Anexo B definitivo (falta la validación de medidas DAX dentro de Power BI). `Control_Poblacion_Expandida.csv` contiene controles de auditoría; no es una tabla necesaria para el modelo semántico.
