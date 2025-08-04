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

def cargar_expedientes(env):
    with open('data/expedientes_demo.csv', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            paciente = env['res.partner'].search([('name', '=', row['patient'])], limit=1)
            env['medical.record'].create({
                'patient_id': paciente.id if paciente else False,
                'diagnosis': row['diagnosis'],
                'date': row['date'],
            })

def cargar_unidades_inmobiliarias(env):
    with open('data/unidades_inmobiliarias.csv', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            env['product.product'].create({
                'name': row['name'],
                'type': 'service',
                'list_price': float(row['precio']),
                'categ_id': env['product.category'].search([('name', '=', row['proyecto'])], limit=1).id,
                'x_tipo_unidad': row['tipo_unidad'],
                'x_metros_cuadrados': float(row['metros_cuadrados']),
                'x_habitaciones': int(row['habitaciones']),
                'x_nivel': row['nivel'],
                'x_fecha_entrega': row['fecha_entrega'],
                'x_estado_venta': row['estado_venta'],
                'x_etiquetas': row['etiquetas'],
                'x_documentos': row['documentos'],
                'x_imagen': row['imagen'],
                'x_descripcion': row['descripcion'],
            })

def main(env):
    cargar_clientes(env)
    cargar_expedientes(env)
    cargar_unidades_inmobiliarias(env)

# Ejecutar desde shell Odoo:
# odoo shell -d <db> -c <config>
# >>> import data.init_data as demo; demo.main(env)
