# Exportar estimaciones de R sin recalcular incertidumbre en Power BI.
p3_leer_evidencia <- function(n) {
  read.csv2(file.path('resultados','inferencia', paste0(n, '.csv')),
            stringsAsFactors = FALSE, check.names = FALSE, na.strings = c('NA',''))
}
p3_sources <- c(Fact_MediasInferenciales = '01_medias_diseno',
                Fact_Contrastes = '02_contrastes',
                Fact_Interacciones = '09_interacciones_Z1_Z2',
                Fact_BrechasAjustadas = '10_brechas_ajustadas',
                Fact_AporteFamiliar = '12_aporte_familiar_ajustado',
                Fact_TamanosCeldas = '13_tamanios_celdas')
p3_ev <- lapply(p3_sources, p3_leer_evidencia)
for (n in names(p3_ev)) {
  t <- p3_ev[[n]]
  if (n %in% c('Fact_Interacciones','Fact_BrechasAjustadas','Fact_AporteFamiliar')) {
    names(t)[names(t) == 'n'] <- 'n_dominio'
  }
  if (n == 'Fact_Contrastes') t$n_dominio <- rep(7451L, nrow(t))
  t <- cbind(Estimacion_ID = seq_len(nrow(t)), t)
  p3_ev[[n]] <- t
  p3_write(t, 'evidencia', n)
}
