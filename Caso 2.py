#Definicion datos historico
total_creditos = 1000
incumplimientos_totales = 120
clientes_alto_riesgo = 200
incumplimientos_alto_riesgo = 60

#Calculo probabilidad marginal P(Incumplimiento)
#Casos favorables (total de incumplimientos) / Casos posibles (total de creditos)
p_incumplimiento = incumplimientos_totales / total_creditos

#Calculo de la probabilidad condicional: P(Incumplimiento | AltoRiesgo)
#Casos favorables (incumplimientos dentro del alto riesgo) / Casos posibles (total de alto riesgo)
p_incumplimiento_dado_alto_riesgo = incumplimientos_alto_riesgo / clientes_alto_riesgo

#Resultados
print(f"2. P(Incumplimiento): {p_incumplimiento:.2f} ({p_incumplimiento * 100}%)")
print(f"3. P(Incumplimiento | AltoRiesgo): {p_incumplimiento_dado_alto_riesgo:.2f} ({p_incumplimiento_dado_alto_riesgo * 100}%)")