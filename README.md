# Rezago educativo adolescente y condiciones familiares en Colombia

**Un estudio exploratorio, inferencial y de visualización interactiva con microdatos de la Encuesta Nacional de Calidad de Vida (ECV) 2025.**

[![Evidencia reproducible](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/analisis-ecv.yml/badge.svg)](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/analisis-ecv.yml)
[![Modelo dimensional Parte 3](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/modelo-parte3.yml/badge.svg)](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/modelo-parte3.yml)

## Entregables y acceso directo

| Componente | Ubicación |
| --- | --- |
| Código reproducible y ETL | [codigo/](codigo/) y [run/generar_parte3.R](run/generar_parte3.R) |
| Modelo dimensional definitivo | [modelo/](modelo/) |
| Tablero con datos importados | [ECV2025_Parte3_Final.pbix](powerbi/ECV2025_Parte3_Final.pbix) |
| Medidas DAX y consultas Power Query | [powerbi/](powerbi/) |
| Anexos A–D en LaTeX y capturas | [docs/parte3/anexos_finales/](docs/parte3/anexos_finales/) |
| Evidencias de validación | [docs/parte3/evidencia/](docs/parte3/evidencia/) |
| Guía de cierre técnico | [LEEME_ENTREGA_TECNICA.md](LEEME_ENTREGA_TECNICA.md) |
| Informe final integrado | [Descargar informe final (PDF)](docs/parte3/ECV2025_Parte3_Informe_Final.pdf) |

**Estado técnico:** 26/26 controles registrados del ETL, 251/251 resultados exportados de Power BI y 12/12 medias condicionadas con el diseño muestral utilizado en R. El modelo, el tablero, los cuatro anexos y el informe final integrado están publicados y disponibles para su consulta.

## Una pregunta de interés público

La acumulación de rezago en la trayectoria escolar plantea un desafío para comprender las condiciones en las que adolescentes avanzan por el sistema educativo. Reconocer asociaciones entre trayectorias escolares y características de sus hogares puede ayudar a formular diagnósticos más precisos, pero requiere separar los patrones observados de lo que realmente permite inferir una encuesta.

> **Pregunta de negocio:** ¿Qué características económicas y familiares convendría priorizar en una caracterización diagnóstica inicial del rezago educativo de adolescentes de 15 y 16 años, para orientar el trabajo de la Subdirección de Permanencia del Ministerio de Educación Nacional?

Este proyecto investiga esa pregunta mediante datos públicos del **DANE**. El Ministerio es el *decisor de referencia del ejercicio*, no un patrocinador del estudio. **No se atribuye causalidad ni se proponen decisiones automáticas de intervención.**

## Qué investigamos

| Dimensión | Variable | Sentido de la comparación |
| --- | --- | --- |
| Resultado (`Y`) | Rezago en escolaridad alcanzada, medido en grados | Intensidad, no solo asistencia o inasistencia |
| Condición económica (`X`) | Suficiencia percibida de ingresos | Insuficientes, justo alcanzan, superan los gastos mínimos |
| Contexto laboral (`Z1`) | Ocupación del jefe del hogar | Ocupado frente a no ocupado |
| Composición familiar (`Z2`) | Menores de 18 años residentes | Un menor frente a dos o más |

El rezago es un **indicador construido por el equipo** a partir de la edad y la escolaridad reportada; **no es la medida oficial de extraedad del MEN**.

Se consideran dos especificaciones del indicador:

- **Principal:** `Y = max(0, edad - 6 - grados_aprobados)`.
- **Alternativa:** `Y_alt = max(0, edad - 7 - grados_aprobados)`.

La ECV 2025 es transversal: el estudio describe asociaciones, no mecanismos causales ni trayectorias individuales a lo largo del tiempo.

## Evidencia principal reproducida

| Indicador | Valor |
| --- | ---: |
| Adolescentes de 15–16 años identificados | 7.792 |
| Observaciones con rezago comparable | 7.717 |
| Comparación económica principal | 7.451 |
| Rezago medio ponderado, ingresos insuficientes | 1,741 grados |
| Rezago medio ponderado, ingresos que justo alcanzan | 1,104 grados |
| **Brecha estimada** | **0,636 grados** |
| **Intervalo de confianza del 95 %** | **[0,504; 0,768] grados** |
| Valor p bilateral | 5,25 × 10⁻²¹ |

![Medias ponderadas de rezago por suficiencia económica, con intervalos de confianza del 95 %](docs/figuras/02_medias_ponderadas_ic95.png)

**Lectura:** la insuficiencia económica percibida está asociada con un rezago medio mayor bajo la especificación estadística utilizada. La diferencia es detectada estadísticamente, pero su interpretación para decisiones educativas requiere discutir magnitud, cobertura, medición y explicaciones alternativas.

No justifica, por sí sola, asignar apoyos ni afirmar que los ingresos causen rezago.

La estimación utiliza factores de expansión, estratos y segmentos públicos de la ECV. La varianza se calcula mediante una **aproximación de encuesta compleja**, sin presentarla como reproducción exacta del estimador oficial del DANE.

[Consultar evidencia e incertidumbre](docs/evidencia.md).

## Profundización: ¿cambia la brecha según el contexto familiar?

Después del contraste principal se incorporó una profundización inferencial para estudiar si la asociación entre suficiencia percibida de ingresos y rezago educativo cambia según las características familiares.

Para ello se utilizaron modelos de regresión con diseño muestral aproximado mediante `survey::svyglm()`.

### Contrastes de interacción

Se estimaron las interacciones entre suficiencia económica y las variables familiares `Z1` y `Z2`, tanto con el indicador principal como con su definición alternativa.

| Contraste | Diferencia entre brechas | Valor p bilateral |
| --- | ---: | ---: |
| Ocupación del jefe (`Z1`) | +0,1374 | 0,4666 |
| Número de menores (`Z2`) | −0,1877 | 0,2673 |
| `Z1` con definición alternativa de rezago | +0,0393 | 0,8110 |
| `Z2` con definición alternativa de rezago | −0,1284 | 0,3911 |

**Hallazgo:** los contrastes no proporcionan evidencia estadística suficiente para afirmar que la brecha económica varíe entre las categorías familiares estudiadas.

Esto **no demuestra igualdad entre las brechas**. Los resultados indican que las diferencias estimadas entre ellas son compatibles con la incertidumbre del procedimiento empleado.

Las interacciones se consideran exploratorias, ya que las preguntas se formularon a partir de patrones previamente observados en los mismos microdatos. El análisis también incorpora corrección de Holm para las dos interacciones examinadas en cada definición del resultado.

### Modelos ajustados

Adicionalmente, se estimaron modelos aditivos para examinar las asociaciones económicas y familiares con el nivel medio de rezago.

Entre sus resultados:

- La brecha económica ajustada por `Z1` y `Z2` fue de aproximadamente **0,5969 grados**.
- Los hogares con dos o más menores presentaron una asociación ajustada de **0,2221 grados adicionales de rezago** frente a hogares con un menor.
- Para esta última asociación, el intervalo del 95 % fue **[0,0805; 0,3636]**, con **p = 0,0021**.

**Interpretación:** la composición familiar aporta información sobre diferencias en el nivel medio de rezago, incluso después del ajuste estadístico considerado. Sin embargo, no se identificó evidencia suficiente de que modifique la brecha económica entre los grupos de ingresos.

Los modelos ajustados no representan estimaciones causales y sus resultados dependen de la especificación y las variables incluidas.

### Sensibilidad y relevancia sustantiva

La comparación principal estimó una brecha de **0,6361 grados**, mientras que la definición alternativa del rezago produjo **0,5144 grados**.

El criterio de **0,5 grados** se utiliza como referencia operativa propuesta por el equipo, no como umbral oficial del MEN ni como regla de focalización.

La dirección positiva de la asociación se mantiene con ambas definiciones, pero no resulta robusto afirmar que su magnitud supere los 0,5 grados.

La sensibilidad metodológica y las interacciones familiares ayudan a delimitar las conclusiones, sin sustituir la validación educativa de la variable de rezago.

## De las preguntas a las decisiones

1. **Explorar:** ¿cómo varía la intensidad del rezago según suficiencia económica y condiciones del hogar?
2. **Inferir:** ¿cuál es la magnitud poblacional estimada de la brecha y qué incertidumbre la acompaña?
3. **Comprobar estabilidad:** ¿cambia la lectura al usar otra referencia de edad y grado?
4. **Profundizar:** ¿la asociación económica cambia según la ocupación del jefe o la cantidad de menores residentes?
5. **Complementar:** ¿qué información adicional aportan las condiciones familiares al ajustar las comparaciones?
6. **Decidir:** ¿qué dimensiones conviene conservar y qué evidencia adicional hace falta antes de utilizarlas institucionalmente?

La investigación respalda conservar la suficiencia percibida de ingresos (`P9090`) como dimensión económica de la caracterización inicial.

La composición familiar (`Z2`) y la ocupación del jefe (`Z1`) se mantienen como dimensiones contextuales, con distinto grado de evidencia sobre su asociación con el resultado.

No se incorporaron ACP, segmentación ni modelos predictivos únicamente por complejidad. Se priorizaron contrastes de interacción y modelos ajustados por su relación directa con las preguntas derivadas de la exploración.

**La decisión diagnóstica es provisional:** conservar las dimensiones informativas, validar la medición del rezago y evitar interpretaciones causales o reglas automáticas de atención individual.

## Parte 3 — Modelo dimensional y visualización interactiva

La tercera entrega integra la exploración y la inferencia previas con un modelo dimensional y un tablero de Power BI. Se conserva la pregunta de negocio, la población, las definiciones y las estimaciones de las Partes 1 y 2; no se plantean nuevas hipótesis.

### Modelo de datos

La tabla central `Fact_Adolescentes` tiene un grano de un adolescente de 15 o 16 años y conserva 7.792 filas, incluidas 75 sin rezago comparable. Las seis dimensiones tienen relaciones activas 1:N, con filtro unidireccional hacia el hecho. Las seis tablas de evidencia inferencial son independientes de la estrella descriptiva: sus estimaciones, errores e intervalos no son sumables ni se recalculan bajo filtros arbitrarios.

Los 13 CSV analíticos están en `modelo/hechos/`, `modelo/dimensiones/` y `modelo/evidencia/`; esta última carpeta incluye además tres archivos de control. El identificador de adolescente es técnico, sin las llaves originales de encuesta. El catálogo contiene 40 medidas DAX, incluidas medidas auxiliares y de auditoría.

[Anexo A — modelo dimensional](docs/parte3/anexos_finales/anexo_a.tex) · [Anexo C — diccionario de medidas](docs/parte3/anexos_finales/anexo_c.tex).

![Vista Modelo de Power BI](docs/parte3/anexos_finales/capturas/Modelo_dimensional_Desktop.png)

### Tablero y narrativa

| Página | Propósito | Captura |
| --- | --- | --- |
| Panorama | Contextualizar la población y comparar el rezago según suficiencia percibida de ingresos. | [Página 1](docs/parte3/anexos_finales/capturas/pagina_1.png) |
| Contexto familiar | Explorar diferencias según ocupación del jefe y número de menores. | [Página 2](docs/parte3/anexos_finales/capturas/pagina_2.png) |
| Robustez | Contrastar las dos definiciones del rezago y su incertidumbre. | [Página 3](docs/parte3/anexos_finales/capturas/pagina_3.png) |
| Decisión | Sintetizar hallazgos, recomendación y límites para el decisor de referencia. | [Página 4](docs/parte3/anexos_finales/capturas/pagina_4.png) |

![Página Panorama del tablero](docs/parte3/anexos_finales/capturas/pagina_1.png)

El [PBIX definitivo](powerbi/ECV2025_Parte3_Final.pbix) contiene datos importados. Para explorar el tablero se requiere Power BI Desktop; no es necesario reconstruir los microdatos ni actualizar las fuentes. Si se desea actualizar el modelo desde los CSV, configurar la ruta de origen de acuerdo con la [guía de implementación](docs/parte3/guia_implementacion_powerbi.md).

Los filtros interactivos permiten explorar los descriptivos. Los gráficos de intervalos de Contexto familiar y Robustez son elementos gráficos fijos derivados de R; los intervalos de Decisión se presentan como texto fijo. No deben interpretarse como inferencia recalculada para una selección filtrada.

[Anexo D — guion y capturas](docs/parte3/anexos_finales/anexo_d.tex).

### Validación y trazabilidad

| Control | Resultado | Evidencia |
| --- | ---: | --- |
| Integridad y consistencia del ETL (controles registrados) | 26/26 | [Validacion_Modelo_CSV.csv](modelo/evidencia/Validacion_Modelo_CSV.csv) |
| Comparación de resultados exportados de Power BI | 251/251 | [anexo_B_validacion_completado.csv](docs/parte3/evidencia/anexo_B_validacion_completado.csv) |
| Medias ponderadas condicionadas con `survey::svyby` | 12/12 | [Referencias_Condicionadas_R.csv](modelo/evidencia/Referencias_Condicionadas_R.csv) |
| Comparación directa de medias condicionadas R–Power BI | 12/12 | [medias_condicionadas_svyby_vs_PowerBI.csv](docs/parte3/evidencia/medias_condicionadas_svyby_vs_PowerBI.csv) |

Las validaciones comprueban concordancia numérica, no una confirmación estadística independiente ni causalidad. El CSV de Power BI procede de la ejecución entregada por el responsable del tablero. Las doce medias condicionadas se comprobaron con el diseño de encuesta utilizado en el estudio en la [ejecución #5 de GitHub Actions](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/runs/47973965613), commit `f4fe289`. Se verificó el contenido estadístico del ZIP compartido, pero su hash no coincide con el digest remoto: no se afirma identidad binaria del ZIP.

[Anexo B — validación resumida](docs/parte3/anexos_finales/anexo_b.tex). La matriz de referencia se conserva en [anexo_B_validacion.csv](docs/parte3/anexo_B_validacion.csv), separada de los resultados comprobados. Los controles del ETL y de Power BI no se suman como pruebas independientes de una hipótesis estadística.

## Explorar el repositorio

```text
.
├── .github/
│   └── workflows/
│       ├── analisis-ecv.yml
│       └── modelo-parte3.yml
├── codigo/
│   ├── parte1/
│   │   └── ECV2025_Parte1_UNICO.R
│   ├── 00_preparar_datos.R
│   ├── 01_inferencia.R
│   ├── 02_figuras.R
│   ├── 03_diagnosticos_diseno.R
│   ├── 04_potencia_futura.R
│   ├── 05_heterogeneidad_familiar.R
│   ├── 06_profundizacion_y_figuras.R
│   └── parte3/
│       ├── 07_etl_dimensional.R
│       ├── 08_exportar_evidencia.R
│       └── 09_validar_modelo.R
├── datos/                       # Microdatos originales ECV 2025
├── docs/
│   ├── metodologia.md
│   ├── evidencia.md
│   ├── registro_decisiones.md
│   ├── contrato_modelo.md
│   ├── auditoria/
│   ├── figuras/
│   └── parte3/
│       ├── anexos_finales/      # A–D en LaTeX y capturas
│       ├── evidencia/           # Validaciones finales
│       ├── anexo_A_modelo_dimensional.md
│       ├── anexo_B_validacion.csv
│       ├── anexo_C_diccionario_medidas.md
│       └── guia_implementacion_powerbi.md
├── modelo/
│   ├── dimensiones/
│   ├── hechos/
│   └── evidencia/
├── modelo preliminar/          # Histórico; no usar como fuente definitiva
├── powerbi/
│   ├── ECV2025_Parte3_Final.pbix
│   ├── consultas_powerquery.md
│   ├── definir_medidas_consulta.dax
│   ├── medidas.dax
│   └── validar_medidas.dax
├── run/
│   ├── README.md
│   ├── analisis_completo.R
│   ├── generar_parte3.R
│   ├── verificar_insumos.R
│   ├── verificar_resultados.R
│   ├── verificar_referencias_condicionadas.R
│   └── validar_powerbi.py
├── README_PARTE3_BASE.md
├── LEEME_ENTREGA_TECNICA.md
└── README.md
```

### Responsabilidades de los scripts

| Script | Función |
| --- | --- |
| `00_preparar_datos.R` | Reconstrucción de variables e integración de microdatos |
| `01_inferencia.R` | Medias ponderadas, contraste principal y sensibilidad |
| `02_figuras.R` | Visualizaciones iniciales del análisis |
| `03_diagnosticos_diseno.R` | Auditoría del diseño muestral y sus supuestos |
| `04_potencia_futura.R` | Escenarios prospectivos de potencia y tamaño muestral |
| `05_heterogeneidad_familiar.R` | Contraste exploratorio inicial de interacción con `Z2` |
| `06_profundizacion_y_figuras.R` | Interacciones con `Z1` y `Z2`, modelos ajustados y figuras adicionales |
| `parte3/07_etl_dimensional.R` | Exportación del hecho y las seis dimensiones |
| `parte3/08_exportar_evidencia.R` | Exportación de las seis tablas inferenciales |
| `parte3/09_validar_modelo.R` | Validación de integridad, cifras y evidencia exportada |
| `run/verificar_referencias_condicionadas.R` | Comprobación de las doce medias ponderadas con el diseño utilizado en R |
| `run/validar_powerbi.py` | Comparación de resultados DAX exportados con la matriz de referencia |

**Ruta de lectura sugerida:**

[Metodología](docs/metodologia.md) → [Evidencia](docs/evidencia.md) → [Registro de decisiones](docs/registro_decisiones.md) → [Ejecución reproducible de Partes 1 y 2](run/README.md) → [Cierre técnico de Parte 3](LEEME_ENTREGA_TECNICA.md).

## Reproducir el análisis

**Requisitos:**

- R instalado.
- Paquete [`survey`](https://cran.r-project.org/package=survey).
- Archivos originales de la ECV 2025 disponibles en `datos/`.
- Python 3, únicamente para repetir la comparación de los resultados exportados de Power BI.
- Power BI Desktop, únicamente para explorar o comprobar nuevamente el PBIX.

El programa contempla nombres de archivos con codificaciones irregulares identificadas en algunas descargas de Windows.

### Partes 1 y 2 desde la terminal

Ejecutar desde la raíz del repositorio:

```bash
Rscript --vanilla run/analisis_completo.R
```

### Partes 1 y 2 desde RStudio

```r
if (!requireNamespace('survey', quietly = TRUE)) {
  install.packages('survey')
}

source('run/analisis_completo.R', encoding = 'UTF-8')
```

El flujo completo:

1. Verifica los microdatos originales.
2. Reconstruye las variables y el marco de análisis.
3. Ejecuta la inferencia principal y los diagnósticos.
4. Calcula los escenarios prospectivos de potencia.
5. Estima las interacciones familiares.
6. Genera las figuras originales y complementarias.
7. Ejecuta las verificaciones automáticas de integridad.

Las salidas locales de inferencia y visualización se almacenan en `resultados/` y `figuras/` y no se versionan.

### Parte 3 desde la terminal

Desde la raíz, con R y `survey` instalados:

```bash
Rscript --vanilla -e "source('run/generar_parte3.R', encoding='UTF-8'); source('run/verificar_referencias_condicionadas.R', encoding='UTF-8')"
```

Este comando incluye el pipeline de las entregas anteriores, exporta las tablas dimensionales, valida los CSV y comprueba las doce medias condicionadas en una misma sesión. No hace falta ejecutar primero `analisis_completo.R` por separado. Las salidas dimensionales se escriben en `modelo/`, carpeta que contiene también la versión definitiva publicada.

Desde RStudio, en una sesión limpia y con el directorio de trabajo en la raíz:

```r
if (!requireNamespace('survey', quietly = TRUE)) {
  install.packages('survey')
}

source('run/generar_parte3.R', encoding = 'UTF-8')
source('run/verificar_referencias_condicionadas.R', encoding = 'UTF-8')
```

### Desde GitHub Actions

También es posible ejecutar el procedimiento sin instalar R localmente. En la pestaña **Actions**, seleccionar el workflow correspondiente y ejecutar **Run workflow** sobre la rama `main`. Una vez concluida satisfactoriamente la ejecución, descargar los artefactos de su página de resultados.

| Workflow | Artefactos |
| --- | --- |
| [ECV 2025 \| Evidencia reproducible](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/analisis-ecv.yml) | `evidencia-ecv-2025` |
| [ECV 2025 \| Modelo dimensional Parte 3](https://github.com/hernanchoporras-afk/evd-ecv2025/actions/workflows/modelo-parte3.yml) | `modelo-ecv-2025-parte3`, `evidencia-ecv-2025-parte3` |

Los artefactos tienen una retención de 30 días. El modelo definitivo y las evidencias de cierre se conservan también en el repositorio. El workflow original verifica los resultados principales y la consistencia de las estimaciones de heterogeneidad para `Z2`; el workflow de Parte 3 añade las exportaciones y validaciones dimensionales. GitHub Actions no ejecuta Power BI Desktop.

No se requiere semilla aleatoria, pues los procedimientos incorporados no utilizan remuestreo estocástico. Cada ejecución registra las versiones efectivas de R y los paquetes utilizados.

### Repetir la comparación de Power BI

Con Python 3, sin dependencias adicionales, desde la raíz:

```bash
python run/validar_powerbi.py docs/parte3/evidencia/Validacion_251_original.csv
```

El comparador genera `docs/parte3/anexo_B_validacion_completado.csv` por defecto; la evidencia final publicada se conserva en `docs/parte3/evidencia/`. Para una nueva comprobación del PBIX, ejecutar [validar_medidas.dax](powerbi/validar_medidas.dax) en una consulta DAX nueva sobre el modelo guardado, exportar las columnas `Caso` y `Valor_PowerBI`, y ejecutar el comparador con ese archivo. No se deben ajustar las referencias para hacer pasar las pruebas.

La carpeta [modelo preliminar/](modelo%20preliminar/) se conserva únicamente como registro histórico y no debe usarse para reconstruir el tablero definitivo.

## Visualizaciones disponibles

Además de las figuras iniciales, la profundización incorporó nuevas visualizaciones:

| Archivo | Contenido |
| --- | --- |
| `01_distribucion_grupos.png` | Distribuciones muestrales sin ponderar |
| `01_distribucion_grupos_ponderada.png` | Distribuciones ponderadas de rezago |
| `02_medias_ponderadas_ic95.png` | Medias ponderadas e intervalos del 95 % |
| `03_contraste_diseno_vs_welch.png` | Comparación de procedimientos inferenciales |
| `04_forest_sensibilidad_Y.png` | Sensibilidad a la definición del rezago y referencia de 0,5 grados |
| `05_brechas_familiares_ponderadas.png` | Brechas económicas por condición familiar |
| `06_diferencia_entre_brechas.png` | Contrastes directos de heterogeneidad |

Las figuras estadísticas de esta tabla se generan mediante R a partir de los microdatos y los estimadores calculados. El tablero de la Parte 3 integra visuales descriptivos de Power BI y evidencia gráfica fija de R.

## Fuentes, límites y responsabilidad académica

- **Fuente primaria:** [DANE, ECV 2025 y microdatos](https://microdatos.dane.gov.co/index.php/catalog/905).
- **Marco de variables:** [Diccionario ECV 2025](https://microdatos.dane.gov.co/index.php/catalog/905/data-dictionary).
- **Método de recolección:** [Metodología general ECV 2025](https://www.dane.gov.co/files/operaciones/ECV/met-ECV-2025.pdf).
- **Contexto educativo:** [MEN, indicador de extraedad](http://bi.mineducacion.gov.co:8380/eportal/web/sineb/f5.-extraedad).
- **Código y decisiones:** elaborados por el equipo investigador; no constituyen publicaciones oficiales del DANE ni del MEN.

Los resultados se interpretan bajo una aproximación declarada al diseño muestral complejo de la ECV y están sujetos a limitaciones de medición, cobertura, selección de hipótesis y ausencia de seguimiento longitudinal.

El estudio forma parte de **Exploración y Visualización de Datos para lo Socioeconómico (MECA-4603)**.

Su alcance integra la exploración, la inferencia estadística, la sensibilidad, la profundización familiar, el modelo dimensional reproducible y la visualización interactiva orientada a una decisión diagnóstica. El tablero, los anexos técnicos y el informe final integrado están publicados, completando los entregables de las tres partes del proyecto.


## Versiones oficiales de las entregas académicas

El repositorio conserva el desarrollo acumulativo del proyecto. Para facilitar la evaluación independiente de cada entrega, se identifican las siguientes versiones mediante commits específicos:

| Entrega | Fecha | Versión del repositorio |
| --- | --- | --- |
| Parte 2 — Inferencia y profundización | 21 de noviembre de 2026 | [Consultar versión original](https://github.com/hernanchoporras-afk/evd-ecv2025/tree/fc32c3692d545f4aa19f374caf1dcd5fabc4fe8d) |
| Parte 3 — Visualización y construcción de historias con datos | 8 de diciembre de 2026 | [Consultar versión definitiva](https://github.com/hernanchoporras-afk/evd-ecv2025/tree/edf2544189801c38db66e84e0b33be059ef28b52) |

### Descarga de las versiones

- [Parte 2 — Código y datos (ZIP)](https://github.com/hernanchoporras-afk/evd-ecv2025/archive/fc32c3692d545f4aa19f374caf1dcd5fabc4fe8d.zip)
- [Parte 3 — Código, datos y entregables (ZIP)](https://github.com/hernanchoporras-afk/evd-ecv2025/archive/edf2544189801c38db66e84e0b33be059ef28b52.zip)

### Trazabilidad entre entregas

La Parte 3 amplía el trabajo de la Parte 2 mediante el modelo dimensional, los procesos ETL, Power BI, las validaciones y los anexos técnicos.

El código estadístico, los microdatos, la metodología y las evidencias originales de la Parte 2 se mantienen sin modificaciones. El README principal se actualizó para documentar la evolución del proyecto.

La versión histórica de la Parte 2 corresponde al último commit registrado antes del cierre del 21 de noviembre de 2026, en hora colombiana.

[Consultar diferencias entre las versiones](https://github.com/hernanchoporras-afk/evd-ecv2025/compare/fc32c3692d545f4aa19f374caf1dcd5fabc4fe8d...edf2544189801c38db66e84e0b33be059ef28b52).


**Equipo:** Hernán Felipe Yepes, Martín Santiago Gonzales y Jaime Alejandro Parra.
