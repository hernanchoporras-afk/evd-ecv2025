# Validacion del CSV generado frente a la salida estadistica de R.
p3_read <- function(carpeta, nombre) {
  read.csv(file.path('modelo', carpeta, paste0(nombre, '.csv')),
           stringsAsFactors = FALSE, check.names = FALSE, na.strings = '')
}
p3_f <- p3_read('hechos','Fact_Adolescentes')
stopifnot(nrow(p3_f) == 7792L, !anyDuplicated(p3_f$Adolescente_ID),
          all(is.finite(p3_f$FEX_C) & p3_f$FEX_C > 0),
          all(is.na(p3_f$Y) == (p3_f$Validez_ID == 2L)),
          all(is.na(p3_f$Y_alt) == is.na(p3_f$Y)))
for (n in names(p3_dims)) {
  d <- p3_read('dimensiones', n); k <- names(d)[1]
  stopifnot(!anyDuplicated(d[[k]]), !anyNA(d[[k]]),
            !anyNA(p3_f[[k]]), all(p3_f[[k]] %in% d[[k]]))
}
v <- p3_f[p3_f$Validez_ID == 1L, ]
med <- function(x, col = 'Y') weighted.mean(x[[col]], x$FEX_C)
medias <- sapply(1:3, function(k) med(v[v$Suficiencia_ID == k, ]))
alt <- sapply(1:2, function(k) med(v[v$Suficiencia_ID == k, ], 'Y_alt'))
bruta <- sapply(1:2, function(k) mean(v$Y[v$Suficiencia_ID == k]))
ref_m <- p3_leer_evidencia('01_medias_diseno')
ref_c <- p3_leer_evidencia('02_contrastes')
ref_m <- ref_m[match(p3_dims$Dim_Suficiencia$Categoria, ref_m$grupo), ]
obs <- c(nrow(p3_f), nrow(v), sum(p3_f$Validez_ID == 2L),
         sum(v$Suficiencia_ID %in% 1:2),
         sapply(1:3, function(k) sum(v$Suficiencia_ID == k)),
         medias, medias[1]-medias[2], diff(rev(alt)), diff(rev(bruta)),
         sum(v$Y >= 8))
ref <- c(7792,7717,75,7451,3524,3927,266,
         ref_m$media_ponderada, ref_c$estimacion[c(1,3,2)],97)
nombres <- c('Seleccionados','Validos','Excluidos','Contraste principal',
             'n insuficientes','n justo alcanzan','n superan',
             'Media insuficientes','Media justo alcanzan','Media superan',
             'Brecha ponderada','Brecha alternativa','Brecha sin ponderar','Rezago >= 8')
# Contrastes puntuales condicionados y tamano de celdas; IC no se agregan.
ref_i <- p3_leer_evidencia('09_interacciones_Z1_Z2')
for (y in c('Y','Y_alt')) for (z in c('Z1','Z2')) {
  k <- if (z == 'Z1') 'Ocupacion_ID' else 'Composicion_ID'
  g <- sapply(1:2, function(j) {
    sub <- v[v[[k]] == j, ]
    med(sub[sub$Suficiencia_ID == 1L, ], y) - med(sub[sub$Suficiencia_ID == 2L, ], y)
  })
  r <- ref_i[ref_i$resultado == y & ref_i$variable == z, ]
  stopifnot(nrow(r) == 3L)
  obs <- c(obs,g,g[2]-g[1]); ref <- c(ref,r$estimacion)
  nombres <- c(nombres,paste(y,z,c('brecha grupo 1','brecha grupo 2','interaccion')))
}
res <- data.frame(Control = nombres, Referencia_R = ref, Modelo_CSV = obs,
                  Diferencia = obs-ref, Tolerancia = 1e-8)
res$Tolerancia[c(1:7,14)] <- 0
res$Estado <- ifelse(abs(res$Diferencia) <= res$Tolerancia, 'OK','ERROR')
# El n de los contrastes de subgrupos no se toma del n global del modelo.
ref_n <- p3_leer_evidencia('13_tamanios_celdas')
for (i in seq_len(nrow(ref_n))) {
  r <- ref_n[i, ]; d <- if(r$variable == 'Z1') p3_dims$Dim_Ocupacion_Jefe else p3_dims$Dim_Composicion
  j <- match(r$grupo,d$Categoria); x <- match(r$X,p3_dims$Dim_Suficiencia$Categoria)
  stopifnot(sum(v[[names(d)[1]]] == j & v$Suficiencia_ID == x) == r$n_observado)
}
# Las tablas de evidencia deben preservar cada valor exportado.
for (n in names(p3_ev)) {
  leida <- p3_read('evidencia', n)
  esperado <- p3_ev[[n]]
  stopifnot(isTRUE(all.equal(leida, esperado, check.attributes = FALSE, tolerance = 1e-12)))
}
p3_write(res, 'evidencia', 'Validacion_Modelo_CSV')
p3_write(data.frame(Indicador=c('Poblacion expandida seleccionada','Poblacion expandida valida'),
                    Valor=c(sum(p3_f$FEX_C),sum(v$FEX_C))), 'evidencia','Control_Poblacion_Expandida')
print(res, row.names = FALSE)
stopifnot(all(res$Estado == 'OK'))
cat('\nParte 3: controles CSV aprobados. Falta validar las medidas en Power BI.\n')
