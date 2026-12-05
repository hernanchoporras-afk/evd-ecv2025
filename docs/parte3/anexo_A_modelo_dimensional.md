# Anexo A. Modelo de datos — borrador verificable

Grano principal: una fila por adolescente de 15 o 16 años identificado en la ECV 2025; incluye 75 observaciones sin escolaridad comparable. La tabla contiene mediciones individuales y el factor FEX_C del archivo de diseño. El modelo en estrella propuesto se valida al implementarlo en Power BI.

```mermaid
erDiagram
    Dim_Suficiencia ||--o{ Fact_Adolescentes : Suficiencia_ID
    Dim_Ocupacion_Jefe ||--o{ Fact_Adolescentes : Ocupacion_ID
    Dim_Composicion ||--o{ Fact_Adolescentes : Composicion_ID
    Dim_Adolescente ||--o{ Fact_Adolescentes : Edad_ID
    Dim_Asistencia ||--o{ Fact_Adolescentes : Asistencia_ID
    Dim_Validez ||--o{ Fact_Adolescentes : Validez_ID
```

Sustituir o complementar este diagrama con una captura real de la vista Modelo del PBIX; no presentar el diagrama propuesto como implementación verificada. Las seis tablas de evidencia permanecen desconectadas; cada estimación conserva su dominio y grano.

| Tabla | Tipo | Grano | Llave primaria | Relación | Filas | Origen / transformación |
|---|---|---|---|---|---:|---|
| Fact_Adolescentes | Hechos | Adolescente de 15–16 años | Adolescente_ID | Seis FK a dimensiones | 7792 | `codigo/parte3/07_etl_dimensional.R`; base y dis reconstruidos por Partes 1 y 2 |
| Dim_Suficiencia | Dimensión | Una categoría: 3 categorías de suficiencia económica | Suficiencia_ID | 1:N hacia Fact_Adolescentes; filtro único | 3 | `07_etl_dimensional.R` |
| Dim_Ocupacion_Jefe | Dimensión | Una categoría: 2 categorías de ocupación ampliada del jefe | Ocupacion_ID | 1:N hacia Fact_Adolescentes; filtro único | 2 | `07_etl_dimensional.R` |
| Dim_Composicion | Dimensión | Una categoría: 2 categorías de cantidad de menores | Composicion_ID | 1:N hacia Fact_Adolescentes; filtro único | 2 | `07_etl_dimensional.R` |
| Dim_Adolescente | Dimensión | Una categoría: 2 edades: 15 y 16 | Edad_ID | 1:N hacia Fact_Adolescentes; filtro único | 2 | `07_etl_dimensional.R` |
| Dim_Asistencia | Dimensión | Una categoría: 2 condiciones de asistencia | Asistencia_ID | 1:N hacia Fact_Adolescentes; filtro único | 2 | `07_etl_dimensional.R` |
| Dim_Validez | Dimensión | Una categoría: 2 condiciones de comparabilidad de Y | Validez_ID | 1:N hacia Fact_Adolescentes; filtro único | 2 | `07_etl_dimensional.R` |
| Fact_MediasInferenciales | Evidencia de grano distinto | Categoría X | Estimacion_ID | Independiente | 3 | `08_exportar_evidencia.R`, resultados/inferencia/01_medias_diseno.csv |
| Fact_Contrastes | Evidencia de grano distinto | Contraste y especificación | Estimacion_ID | Independiente | 3 | `08_exportar_evidencia.R`, resultados/inferencia/02_contrastes.csv |
| Fact_Interacciones | Evidencia de grano distinto | Indicador, Z, contraste y grupo | Estimacion_ID | Independiente | 12 | `08_exportar_evidencia.R`, resultados/inferencia/09_interacciones_Z1_Z2.csv |
| Fact_BrechasAjustadas | Evidencia de grano distinto | Indicador y modelo aditivo | Estimacion_ID | Independiente | 4 | `08_exportar_evidencia.R`, resultados/inferencia/10_brechas_ajustadas.csv |
| Fact_AporteFamiliar | Evidencia de grano distinto | Indicador y coeficiente familiar | Estimacion_ID | Independiente | 4 | `08_exportar_evidencia.R`, resultados/inferencia/12_aporte_familiar_ajustado.csv |
| Fact_TamanosCeldas | Evidencia de grano distinto | Z, X y grupo | Estimacion_ID | Independiente | 8 | `08_exportar_evidencia.R`, resultados/inferencia/13_tamanios_celdas.csv |
| Medidas | Tabla técnica | Una fila auxiliar oculta | No aplica | Sin relaciones | 1 (propuesta) | Tabla manual de medidas explícitas en Power BI |

Los archivos de control `Validacion_Modelo_CSV.csv` y `Control_Poblacion_Expandida.csv` no se importan como tablas analíticas. La incertidumbre procede de R y no se recalcula mediante supuestos de independencia en DAX. Identificadores de encuesta, estrato y segmento quedan en R.
