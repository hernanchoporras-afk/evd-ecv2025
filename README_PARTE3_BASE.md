# ECV 2025 — Parte 3 | Paquete inicial (ETL dimensional)

## Instalación

1. Abrir la raíz de la copia de GitHub de `evd-ecv2025` actualizada a la versión final de la Parte 2. Crear la rama `parte-3-visualizacion`.
2. Extraer el ZIP fuera del repositorio. Copiar `codigo/parte3/`, `run/generar_parte3.R` y `docs/parte3/` respetando las rutas. No sustituir el directorio `codigo/` o `run/` original.
3. Desde la raíz, ejecutar `Rscript --vanilla run/generar_parte3.R`. En RStudio, ejecutar `source('run/generar_parte3.R', encoding='UTF-8')` en una sesión limpia, con la raíz como directorio de trabajo y `survey` instalado.
4. Confirmar `Parte 3: controles CSV aprobados. Falta validar las medidas en Power BI.` y revisar `modelo/evidencia/Validacion_Modelo_CSV.csv`.
5. Usar las tablas de `modelo/` (no `modelo_preliminar/`) para construir el archivo PBIX base. La carpeta preliminar es únicamente una referencia y permite revisar la estructura antes de ejecutar R.

## Estado de verificación

- Las tablas preliminares se reconstruyeron desde los microdatos del respaldo mediante Python y se contrastaron con los resultados del ZIP del 21 de noviembre: 34/34 controles pasaron. La evidencia inferencial preliminar procede del ZIP, no se recalcularon sus intervalos en Python para esta entrega.
- Los scripts R añadidos se prepararon a partir del código final de GitHub. No se han ejecutado en R en este entorno: Rscript no está instalado. La ejecución en la versión oficial es el siguiente control obligatorio.
- No se modificó GitHub ni se creó un PBIX. No existe aún una validación DAX, ni un Anexo B definitivo.
- No se exportan identificadores originales de las personas. No se incluyen los seis CSV de origen en este paquete; deben estar en el repositorio.

Consultar `docs/parte3/contrato_modelo.md` para el grano, relaciones, tipos y restricciones de filtros.
