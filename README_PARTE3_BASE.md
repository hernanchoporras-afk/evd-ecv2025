# ECV 2025 — Parte 3 | Antecedente del ETL dimensional

> **Estado: etapa inicial superada.** Este documento conserva la trazabilidad del paquete de preparación de la Parte 3. Para consultar los entregables actuales, utilizar el [README principal](README.md) y la [guía de cierre técnico](LEEME_ENTREGA_TECNICA.md).

## Antecedentes

El paquete inicial reutilizó el código definitivo de la Parte 2 sin modificarlo. Las tablas preliminares se reconstruyeron independientemente en Python a partir del respaldo de microdatos y el ZIP de evidencia del 21 de noviembre. Los 34 controles preliminares fueron aprobados; los intervalos de confianza se tomaron de la evidencia estadística previa, no se recalcularon en Python. La identidad binaria del respaldo y los microdatos del repositorio no se certificó en aquella etapa.

Los scripts de ETL y validación se incorporaron posteriormente al repositorio y se ejecutaron en GitHub Actions. La carpeta [modelo preliminar/](modelo%20preliminar/) se conserva como antecedente histórico, sin cambiar su nombre. **No es el origen del modelo definitivo.**

## Modelo definitivo y reproducción

El resultado canónico publicado está en [modelo/](modelo/). Para reconstruirlo desde los microdatos de `datos/`, ejecutar desde la raíz con R y `survey` instalados:

```bash
Rscript --vanilla -e "source('run/generar_parte3.R', encoding='UTF-8'); source('run/verificar_referencias_condicionadas.R', encoding='UTF-8')"
```

La ejecución automatizada se encuentra en [GitHub Actions — Modelo dimensional Parte 3](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/modelo-parte3.yml). La [ejecución #5](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/runs/47973965613), commit `f4fe289`, finalizó correctamente e incorporó la verificación de las doce medias condicionadas.

## Estado de verificación

| Componente | Estado | Evidencia |
| --- | --- | --- |
| Controles CSV del ETL registrados | 26/26 | [Validacion_Modelo_CSV.csv](modelo/evidencia/Validacion_Modelo_CSV.csv) |
| Medias ponderadas condicionadas con el diseño de encuesta utilizado | 12/12 | [Referencias_Condicionadas_R.csv](modelo/evidencia/Referencias_Condicionadas_R.csv) |
| Resultados exportados de Power BI | 251/251 | [anexo_B_validacion_completado.csv](docs/parte3/evidencia/anexo_B_validacion_completado.csv) |
| PBIX definitivo | Publicado | [ECV2025_Parte3_Final.pbix](powerbi/ECV2025_Parte3_Final.pbix) |
| Anexos A–D | Publicados | [anexos_finales/](docs/parte3/anexos_finales/) |

El [contrato preliminar](docs/contrato_modelo.md) documenta las decisiones iniciales de grano, relaciones, tipos y filtros. El [Anexo A](docs/parte3/anexos_finales/anexo_a.tex) describe el modelo implementado. Las verificaciones posteriores se documentan en el [Anexo B](docs/parte3/anexos_finales/anexo_b.tex).

No se exportan las llaves originales de las personas. La inferencia conserva los estratos, segmentos y factores de expansión utilizados en R; Power BI consume estimaciones ya calculadas y no reconstruye la incertidumbre bajo filtros arbitrarios.

La concordancia numérica de los resultados no equivale a una validación causal ni a una reproducción exacta del estimador oficial del DANE. La auditoría del tablero se apoyó en sus capturas, estructura, consultas y resultados exportados, sin reejecutar Power BI Desktop durante dicha auditoría.
