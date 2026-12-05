# Reutiliza la cohorte y el archivo de diseño reconstruidos por la Parte 2.
if (!exists('base') || !exists('dis') || !exists('llave_persona')) {
  stop('Ejecute run/generar_parte3.R desde la raiz.')
}
stopifnot(is.data.frame(base), nrow(base) == 7792L,
          !anyDuplicated(base[llave_persona]), !anyDuplicated(dis[llave_persona]))

p3_dir <- 'modelo'
for (d in c('hechos','dimensiones','evidencia')) {
  dir.create(file.path(p3_dir, d), recursive = TRUE, showWarnings = FALSE)
}
p3_write <- function(tabla, carpeta, nombre) {
  write.csv(tabla, file.path(p3_dir, carpeta, paste0(nombre, '.csv')),
            row.names = FALSE, na = '', fileEncoding = 'UTF-8')
}

# FEX_C, estrato y segmento se toman del mismo archivo que usa survey.
p3_dis <- dis[, c(llave_persona, 'FEX_C', 'ESTRATO2020', 'SEGMENTO')]
p3_cohorte <- merge(base[, setdiff(names(base), 'FEX_C')], p3_dis,
                    by = llave_persona, all.x = TRUE, sort = TRUE)
stopifnot(nrow(p3_cohorte) == 7792L,
          !anyDuplicated(p3_cohorte[llave_persona]),
          all(is.finite(p3_cohorte$FEX_C) & p3_cohorte$FEX_C > 0),
          !anyNA(p3_cohorte[, c('ESTRATO2020','SEGMENTO')]))

p3_dims <- list(
  Dim_Suficiencia = data.frame(Suficiencia_ID = 1:3,
    Categoria = c('Insuficientes','Justo alcanzan','Superan')),
  Dim_Ocupacion_Jefe = data.frame(Ocupacion_ID = 1:2,
    Categoria = c('Jefe no ocupado','Jefe ocupado')),
  Dim_Composicion = data.frame(Composicion_ID = 1:2,
    Categoria = c('1 menor','2 o mas menores')),
  Dim_Adolescente = data.frame(Edad_ID = 1:2, Edad = c(15L,16L)),
  Dim_Asistencia = data.frame(Asistencia_ID = 1:2,
    Categoria = c('Estudia','No estudia')),
  Dim_Validez = data.frame(Validez_ID = 1:2,
    Estado = c('Calculable','No comparable'))
)

# ID técnico de fila: no se exportan las llaves originales de encuesta.
p3_fact <- data.frame(
  Adolescente_ID = seq_len(nrow(p3_cohorte)),
  Suficiencia_ID = match(as.character(p3_cohorte$X), p3_dims$Dim_Suficiencia$Categoria),
  Ocupacion_ID = match(as.character(p3_cohorte$Z1), p3_dims$Dim_Ocupacion_Jefe$Categoria),
  Composicion_ID = match(as.character(p3_cohorte$Z2), p3_dims$Dim_Composicion$Categoria),
  Edad_ID = match(p3_cohorte$P6040, p3_dims$Dim_Adolescente$Edad),
  Asistencia_ID = match(as.character(p3_cohorte$asistencia), p3_dims$Dim_Asistencia$Categoria),
  Validez_ID = ifelse(is.na(p3_cohorte$rezago), 2L, 1L),
  Y = p3_cohorte$rezago,
  Y_alt = p3_cohorte$rezago_conservador,
  Grados_Aprobados = p3_cohorte$grados_aprobados,
  FEX_C = p3_cohorte$FEX_C
)
# Estrato y segmento quedan en R: el tablero importa incertidumbre ya calculada.
stopifnot(!anyNA(p3_fact[, 1:7]), sum(is.na(p3_fact$Y)) == 75L)
for (n in names(p3_dims)) p3_write(p3_dims[[n]], 'dimensiones', n)
p3_write(p3_fact, 'hechos', 'Fact_Adolescentes')
