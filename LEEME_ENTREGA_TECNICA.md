# ECV 2025 — Entrega técnica a los compañeros

Paquete adicional de la Parte 3. No sustituye el código de las entregas 1–2, el ETL ni el workflow existente. Basado en los dos ZIP definitivos compartidos (`modelo-ecv-2025-parte3.zip`, `evidencia-ecv-2025-parte3.zip`) y su contrato de datos. Los resultados de Power BI aún no se han generado.

1. Subir `powerbi/`, `docs/parte3/` y los dos scripts nuevos de `run/` a las rutas indicadas en GitHub. Mantener todos los archivos originales. Este README se puede publicar con el nombre actual.
2. Compartir con Persona 2 el [workflow](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/runs/47457799568), la guía `docs/parte3/guia_implementacion_powerbi.md` y `powerbi/`. Puede empezar sin intervención adicional del responsable de ETL.
3. Compartir con Persona 3 las fuentes de evidencia y los borradores de anexos A–C. No dar por cerrados los anexos antes de recibir PBIX y capturas.
4. Recibir de Persona 2 el archivo `resultado_powerbi.csv`, ejecutar `python run/validar_powerbi.py resultado_powerbi.csv`, revisar la matriz completada. Los casos con referencia vacía esperan `BLANK` explícito, no ausencia de una fila.
5. Opcional para reforzar la trazabilidad de medias condicionadas ponderadas: ejecutar `Rscript --vanilla run/verificar_referencias_condicionadas.R` desde la raíz (requiere R y survey). Esta comprobación de 12 celdas no ha sido ejecutada aquí. No necesita modificar los scripts originales.

## Inventario

- `powerbi/medidas.dax`: 40 medidas propuestas, una por bloque.
- `powerbi/definir_medidas_consulta.dax`: alternativa de carga en lote mediante Vista de consulta DAX.
- `powerbi/validar_medidas.dax`: 251 pruebas sobre el modelo guardado.
- `powerbi/consultas_powerquery.md`: función y 13 consultas M tipadas para carga parametrizada.
- `docs/parte3/guia_implementacion_powerbi.md`: pasos completos y guion preliminar.
- `docs/parte3/anexo_A_modelo_dimensional.md`: esquema y tabla de descripción; completar captura real.
- `docs/parte3/anexo_B_validacion.csv`: referencias, tolerancias y columnas pendientes de valores reales de Power BI.
- `docs/parte3/anexo_C_diccionario_medidas.md`: 40 medidas propuestas, fórmulas y casos de referencia; actualizar páginas/objetos reales.
- `run/validar_powerbi.py`: comparador de resultados reales de Power BI con las referencias.
- `run/verificar_referencias_condicionadas.R`: chequeo adicional con el diseño de encuesta original.

Las medidas DAX, consultas M y el PBIX deben validarse en Power BI Desktop. El diseño visual y las definiciones propuestas deben acordarse en equipo. Este paquete no contiene un PBIX ni resultados simulados presentados como reales.
