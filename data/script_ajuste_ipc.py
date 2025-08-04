import csv
from datetime import datetime

# Parámetros de ejemplo
CUOTA_BASE = 250000
IPC_BASE = 2.45  # IPC al inicio del contrato
MES_ACTUAL = '2025-05'

# Leer IPC actual del archivo
def get_ipc_actual(mes):
    with open('data/ipc_ejemplo.csv', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['mes'] == mes:
                return float(row['ipc_acumulado'])
    return IPC_BASE

# Calcular nueva cuota ajustada
def calcular_cuota_ajustada(cuota_base, ipc_actual, ipc_base):
    return round(cuota_base * (ipc_actual / ipc_base), 2)

if __name__ == '__main__':
    ipc_actual = get_ipc_actual(MES_ACTUAL)
    nueva_cuota = calcular_cuota_ajustada(CUOTA_BASE, ipc_actual, IPC_BASE)
    print(f"Cuota base: RD${CUOTA_BASE}")
    print(f"IPC base: {IPC_BASE}% | IPC actual: {ipc_actual}%")
    print(f"Cuota ajustada ({MES_ACTUAL}): RD${nueva_cuota}")
