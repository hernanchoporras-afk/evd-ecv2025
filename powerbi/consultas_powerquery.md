# Consultas M para las 13 tablas

Crear parámetro de texto `RutaModelo` (ruta absoluta de la carpeta extraída; contiene hechos, dimensiones y evidencia). Crear consulta en blanco `fxLeerCSV` con el código siguiente y deshabilitar carga de la función. Crear después una consulta en blanco por tabla, con el nombre exacto del encabezado y pegar su bloque en Editor avanzado. No usar combinación automática de archivos.

```powerquery
(rutaRelativa as text) as table =>
let
    Ruta = Text.TrimEnd(RutaModelo, {"\", "/"}) & "\" & Text.Replace(rutaRelativa, "/", "\"),
    Origen = Csv.Document(File.Contents(Ruta), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Encabezados = Table.PromoteHeaders(Origen, [PromoteAllScalars=true]),
    Nulos = Table.ReplaceValue(Encabezados, "", null, Replacer.ReplaceValue, Table.ColumnNames(Encabezados))
in
    Nulos
```

## Dim_Adolescente

```powerquery
let
    Origen = fxLeerCSV("dimensiones/Dim_Adolescente.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Edad_ID", Int64.Type}, {"Edad", Int64.Type}}, "en-US")
in
    Tipos
```

## Dim_Composicion

```powerquery
let
    Origen = fxLeerCSV("dimensiones/Dim_Composicion.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Composicion_ID", Int64.Type}, {"Categoria", type text}}, "en-US")
in
    Tipos
```

## Dim_Asistencia

```powerquery
let
    Origen = fxLeerCSV("dimensiones/Dim_Asistencia.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Asistencia_ID", Int64.Type}, {"Categoria", type text}}, "en-US")
in
    Tipos
```

## Dim_Ocupacion_Jefe

```powerquery
let
    Origen = fxLeerCSV("dimensiones/Dim_Ocupacion_Jefe.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Ocupacion_ID", Int64.Type}, {"Categoria", type text}}, "en-US")
in
    Tipos
```

## Dim_Suficiencia

```powerquery
let
    Origen = fxLeerCSV("dimensiones/Dim_Suficiencia.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Suficiencia_ID", Int64.Type}, {"Categoria", type text}}, "en-US")
in
    Tipos
```

## Dim_Validez

```powerquery
let
    Origen = fxLeerCSV("dimensiones/Dim_Validez.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Validez_ID", Int64.Type}, {"Estado", type text}}, "en-US")
in
    Tipos
```

## Fact_AporteFamiliar

```powerquery
let
    Origen = fxLeerCSV("evidencia/Fact_AporteFamiliar.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Estimacion_ID", Int64.Type}, {"resultado", type text}, {"variable", type text}, {"contraste", type text}, {"grupo", type text}, {"estimacion", type number}, {"error_estandar", type number}, {"li95", type number}, {"ls95", type number}, {"estadistico_t", type number}, {"p_bilateral", type number}, {"gl_diseno", Int64.Type}, {"gl_residuales_modelo", Int64.Type}, {"n_dominio", Int64.Type}}, "en-US")
in
    Tipos
```

## Fact_BrechasAjustadas

```powerquery
let
    Origen = fxLeerCSV("evidencia/Fact_BrechasAjustadas.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Estimacion_ID", Int64.Type}, {"resultado", type text}, {"variable", type text}, {"contraste", type text}, {"grupo", type text}, {"estimacion", type number}, {"error_estandar", type number}, {"li95", type number}, {"ls95", type number}, {"estadistico_t", type number}, {"p_bilateral", type number}, {"gl_diseno", Int64.Type}, {"gl_residuales_modelo", Int64.Type}, {"n_dominio", Int64.Type}}, "en-US")
in
    Tipos
```

## Fact_Contrastes

```powerquery
let
    Origen = fxLeerCSV("evidencia/Fact_Contrastes.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Estimacion_ID", Int64.Type}, {"comparacion", type text}, {"estimacion", type number}, {"error_estandar", type number}, {"li95", type number}, {"ls95", type number}, {"estadistico_t", type number}, {"gl", type number}, {"p_bilateral", type number}, {"n_dominio", Int64.Type}}, "en-US")
in
    Tipos
```

## Fact_Interacciones

```powerquery
let
    Origen = fxLeerCSV("evidencia/Fact_Interacciones.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Estimacion_ID", Int64.Type}, {"resultado", type text}, {"variable", type text}, {"contraste", type text}, {"grupo", type text}, {"estimacion", type number}, {"error_estandar", type number}, {"li95", type number}, {"ls95", type number}, {"estadistico_t", type number}, {"p_bilateral", type number}, {"gl_diseno", Int64.Type}, {"gl_residuales_modelo", Int64.Type}, {"n_dominio", Int64.Type}, {"p_holm_2_interacciones", type number}}, "en-US")
in
    Tipos
```

## Fact_MediasInferenciales

```powerquery
let
    Origen = fxLeerCSV("evidencia/Fact_MediasInferenciales.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Estimacion_ID", Int64.Type}, {"grupo", type text}, {"n", Int64.Type}, {"media_ponderada", type number}, {"error_estandar", type number}, {"li95", type number}, {"ls95", type number}}, "en-US")
in
    Tipos
```

## Fact_TamanosCeldas

```powerquery
let
    Origen = fxLeerCSV("evidencia/Fact_TamanosCeldas.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Estimacion_ID", Int64.Type}, {"variable", type text}, {"X", type text}, {"grupo", type text}, {"n_observado", Int64.Type}}, "en-US")
in
    Tipos
```

## Fact_Adolescentes

```powerquery
let
    Origen = fxLeerCSV("hechos/Fact_Adolescentes.csv"),
    Tipos = Table.TransformColumnTypes(Origen, {{"Adolescente_ID", Int64.Type}, {"Suficiencia_ID", Int64.Type}, {"Ocupacion_ID", Int64.Type}, {"Composicion_ID", Int64.Type}, {"Edad_ID", Int64.Type}, {"Asistencia_ID", Int64.Type}, {"Validez_ID", Int64.Type}, {"Y", Int64.Type}, {"Y_alt", Int64.Type}, {"Grados_Aprobados", Int64.Type}, {"FEX_C", type number}}, "en-US")
in
    Tipos
```
