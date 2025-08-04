import csv

# Parámetros de ejemplo
INICIAL_PAGADO = 525000
CUOTA_COBRADA = 250000
PORCENTAJE_INICIAL = 3  # 3% sobre inicial
PORCENTAJE_CUOTA = 1    # 1% sobre cuota cobrada

# Calcular comisión sobre inicial
comision_inicial = INICIAL_PAGADO * PORCENTAJE_INICIAL / 100

# Calcular comisión sobre cuota cobrada
comision_cuota = CUOTA_COBRADA * PORCENTAJE_CUOTA / 100

# Total comisión
total_comision = comision_inicial + comision_cuota

print(f"Comisión sobre inicial pagado: RD${comision_inicial}")
print(f"Comisión sobre cuota cobrada: RD${comision_cuota}")
print(f"Total comisión a pagar al agente: RD${total_comision}")
