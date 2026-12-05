# Comprobar E[Y|X,Z] ponderada con el diseño original, sin nuevas hipótesis.
if (!exists("d_valido")) source("run/generar_parte3.R", encoding = "UTF-8")
ref <- read.csv("docs/parte3/anexo_B_validacion.csv", fileEncoding = "UTF-8-BOM", stringsAsFactors = FALSE)
res <- list()
for (z in c("Z1", "Z2")) {
  m <- survey::svyby(~Y, stats::as.formula(paste("~X +", z)), design = d_valido,
                     FUN = survey::svymean, na.rm = TRUE, keep.names = FALSE)
  etiquetas <- paste0("E[Y|X,", z, "] ponderada ", as.character(m$X), " / ", as.character(m[[z]]))
  i <- match(etiquetas, ref$Indicador)
  stopifnot(!anyNA(i), nrow(m) == 6L)
  res[[z]] <- data.frame(Caso = ref$Caso[i], Indicador = etiquetas,
                         Referencia_R = as.numeric(m$Y), Referencia_matriz = ref$Referencia[i],
                         Diferencia = as.numeric(m$Y) - ref$Referencia[i])
}
res <- do.call(rbind, res)
stopifnot(nrow(res) == 12L, all(abs(res$Diferencia) <= 1e-8))
write.csv(res, "modelo/evidencia/Referencias_Condicionadas_R.csv", row.names = FALSE, fileEncoding = "UTF-8")
print(res, row.names = FALSE)
