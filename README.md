# 🚀 Demo Consolidado Odoo – Proyecto Inmobiliario Torre Coral

## Instrucciones de Importación y Uso

### 1. Estructura de Archivos para Importar

**Presupuesto y Avance:**
- `data/presupuesto_itemizado_ejemplo.csv` – Partidas y costos por nivel
- `data/presupuesto_comparativo_ejemplo.csv` – Comparativo presupuesto vs ejecutado
- `data/presupuesto_tabla_dinamica_ejemplo.csv` – Tabla dinámica por categoría
- `data/presupuesto_cuentas_ejemplo.csv` – Partidas vinculadas a cuentas contables
- `data/dashboard_avance_ejemplo.csv` – Avance físico y financiero por tarea
- `data/dashboard_avance_formula_ejemplo.txt` – Fórmulas para dashboard
- `data/dashboard_alertas_ejemplo.csv` – Alertas automáticas

**Plan de Pago y Comisiones:**
- `data/plan_pago_unidad_2a.csv` – Plan de pago estructurado
- `data/plan_pago_comisiones_ejemplo.csv` – Plan de pago + comisiones
- `data/ipc_ejemplo.csv` – Índices IPC para ajuste de cuotas
- `data/comision_agente_reglas.csv` – Reglas de comisión
- `data/spreadsheet_formula_ejemplo.txt` – Fórmulas para Spreadsheet
- `data/script_ajuste_ipc.py` – Script de ajuste automático por IPC
- `data/script_comision_agente.py` – Script de cálculo de comisión

**Flujo de Compra:**
- `data/rfq_varilla_ejemplo.csv` – Solicitud de compra (RFQ)
- `data/cotizaciones_varilla_ejemplo.csv` – Cotizaciones de proveedores
- `data/orden_compra_varilla_ejemplo.csv` – Orden de compra confirmada
- `data/recepcion_varilla_ejemplo.csv` – Recepción de materiales
- `data/factura_varilla_ejemplo.csv` – Factura de proveedor

**Gestión de Proyecto y Documentos:**
- `data/checklist_tarea_ejemplo.txt` – Checklist de tareas
- `data/template_alerta_email.txt` – Plantilla de alerta automática
- `data/template_reporte_avance_email.txt` – Plantilla de reporte semanal
- `data/template_reporte_avance_visual.html` – Plantilla visual para reporte con gráficos
- `data/template_notificacion_rfq.txt` – Notificación de solicitud de compra

**Módulos Personalizados:**
- `modules/commission/` – Módulo para gestión automática de comisiones
- `modules/torre_coral_website/` – Módulo para portal web con ficha técnica automática

---

### 2. Pasos para Importar y Usar el Demo en Odoo

1. **Presupuesto y Avance:**
   - Ve a Spreadsheet y crea hojas nuevas para cada archivo CSV.
   - Copia las fórmulas de los archivos `.txt` en las celdas correspondientes.
   - Configura dashboards y gráficos según los ejemplos.

2. **Plan de Pago y Comisiones:**
   - Importa los archivos de plan de pago y comisiones en Spreadsheet.
   - Usa los scripts `.py` para simular el ajuste IPC y cálculo de comisión.
   - Configura reglas de comisión en el módulo personalizado si lo deseas.

3. **Flujo de Compra:**
   - Ve al módulo Purchase y usa los archivos CSV para simular RFQ, cotizaciones, orden de compra, recepción y factura.
   - Configura aprobaciones y notificaciones usando las plantillas de correo.

4. **Gestión de Proyecto:**
   - Crea el proyecto “Torre Coral” en Project.
   - Organiza tareas y subtareas siguiendo el modelo jerárquico sugerido.
   - Usa Studio para agregar campos personalizados y Documents para asociar archivos.
   - Importa checklist y plantillas de reporte para automatizar alertas y seguimiento.

5. **Módulos Personalizados:**
   - Copia las carpetas de módulos en tu directorio de addons de Odoo.
   - Actualiza la lista de aplicaciones e instala los módulos “Commission Management” y “Torre Coral Website”.
   - Configura los menús, vistas y reglas según las necesidades del demo.

6. **Automatización y Notificaciones:**
   - Configura reglas de servidor para enviar reportes, alertas y notificaciones automáticas usando las plantillas incluidas.
   - Personaliza los destinatarios y el contenido según tu equipo y proyecto.

---

### 3. Recomendaciones para el Demo

- Muestra la estructura jerárquica y la vista Gantt en Project.
- Visualiza dashboards de avance y presupuesto en Spreadsheet.
- Simula el ciclo completo de compra y control financiero.
- Presenta el portal web y la gestión automática de comisiones.
- Explica cómo todo el flujo elimina trabajo manual y mejora la trazabilidad.

---

¿Necesitas ayuda para importar, configurar o personalizar algún flujo? Solicítalo y te lo preparo.
# Odoo Demo Data

# 🎓 Guía para Preparar Demos Odoo con Datos de Demo

## Estructura Recomendada del Proyecto

```
├── README.md
├── data/
│   ├── init_data.py         # Script principal para cargar datos demo
│   ├── clientes_demo.csv    # Ejemplo de clientes ficticios
│   ├── productos_demo.csv   # Ejemplo de productos/servicios
│   ├── expedientes_demo.csv # Ejemplo para sector salud
│   └── ...                  # Otros archivos por sector
├── modules/
│   ├── erply_dgii/
│   ├── erply_medical/
│   ├── erply_retail/
│   └── ...                  # Módulos funcionales ERPly
```

## 1. Preparar la Data de Demo

- Coloca los archivos CSV con datos ficticios en la carpeta `data/`.
- El script `init_data.py` debe leer estos archivos y crear los registros en Odoo usando la API o modelos ORM.

### Ejemplo de `init_data.py`
```python
import csv
from odoo import api, SUPERUSER_ID

def cargar_clientes(env):
    with open('data/clientes_demo.csv', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            env['res.partner'].create({
                'name': row['name'],
                'email': row['email'],
                'phone': row['phone'],
                'customer_rank': 1,
            })

# Repetir para productos, expedientes, etc.

def main(env):
    cargar_clientes(env)
    # cargar_productos(env)
    # cargar_expedientes(env)

# Ejecutar desde shell Odoo:
# odoo shell -d <db> -c <config> -i <modulo> -r <usuario>
# >>> import data.init_data as demo; demo.main(env)
```

## 2. Cargar la Data Demo en Odoo

- En Codespaces: ejecuta el script desde el shell de Odoo tras iniciar la instancia.
- En Odoo.sh: sube los archivos a `/data/` y ejecuta el script desde el entorno de desarrollo.

## 3. Adaptar la Demo por Sector

- Crea ramas por industria (ej. `clinicas-demo`, `retail-demo`).
- Personaliza los archivos CSV y scripts según los flujos y datos típicos del sector.
- Incluye módulos funcionales relevantes en la carpeta `modules/`.

## 4. Checklist para Demo Exitosa

- Valida acceso y permisos de usuarios simulados.
- Revisa que los datos cargados sean realistas.
- Ensaya los flujos principales del cliente.
- Personaliza logo, idioma y moneda.

## 5. Recursos

- [Repositorio de ejemplos por industria](https://github.com/erplydo/erply-demos)
- Plantillas de mensajes post-demo.
- Guía de resolución de errores comunes.

---
¿Necesitas ejemplos de archivos CSV o ayuda con el script de inicialización? Solicítalo y te lo preparo.