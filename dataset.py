import json
import random
from datetime import datetime, timedelta

# Productos y categorías
productos = {
    "Paracetamol": "Medicamentos",
    "Ibuprofeno": "Medicamentos",
    "Amoxicilina": "Medicamentos",
    "Vitamina C": "Suplementos",
    "Omega 3": "Suplementos",
    "Proteína": "Suplementos",
    "Jabón Antibacterial": "Higiene",
    "Shampoo": "Higiene",
    "Pasta Dental": "Higiene",
    "Cubrebocas": "Protección",
    "Alcohol": "Protección",
    "Gel Antibacterial": "Protección"
}

sucursales = [
    "Centro",
    "Norte",
    "Sur",
    "Oriente",
    "Poniente"
]

regiones = [
    "Norte",
    "Sur",
    "Centro",
    "Occidente",
    "Oriente"
]

metodos_pago = [
    "Efectivo",
    "Tarjeta",
    "Transferencia",
    "Pago Movil"
]

incidencias = [
    "Ninguna",
    "Entrega tardía",
    "Producto dañado",
    "Error de inventario",
    "Cancelación"
]

datos = []

fecha_inicio = datetime(2025, 1, 1)

for i in range(1, 1201):

    producto = random.choice(list(productos.keys()))
    categoria = productos[producto]

    registro = {
        "id_venta": i,
        "fecha": (
            fecha_inicio +
            timedelta(days=random.randint(0, 500))
        ).strftime("%Y-%m-%d"),

        "sucursal": random.choice(sucursales),
        "region": random.choice(regiones),

        "producto": producto,
        "categoria": categoria,

        "precio": round(random.uniform(20, 1500), 2),
        "cantidad": random.randint(1, 10),

        "metodo_pago": random.choice(metodos_pago),

        "satisfaccion": random.randint(1, 5),

        "tiempo_entrega": random.randint(1, 7),

        "descuento": random.choice([0, 5, 10, 15, 20]),

        "inventario_restante": random.randint(0, 500),

        "incidencia": random.choice(incidencias)
    }

    # -------------------------
    # VALORES NULOS (5%)
    # -------------------------
    if random.random() < 0.05:
        campo = random.choice([
            "metodo_pago",
            "satisfaccion",
            "incidencia",
            "descuento"
        ])
        registro[campo] = None

    # -------------------------
    # ERRORES DE CAPTURA (3%)
    # -------------------------
    if random.random() < 0.03:

        error = random.choice([
            "producto",
            "categoria",
            "precio",
            "metodo_pago"
        ])

        if error == "producto":
            registro["producto"] = "Paracetmol"

        elif error == "categoria":
            registro["categoria"] = "Medicamntos"

        elif error == "precio":
            registro["precio"] = random.choice([
                -100,
                99999
            ])

        elif error == "metodo_pago":
            registro["metodo_pago"] = "Tarjta"

    datos.append(registro)

# -------------------------
# DUPLICADOS (20 registros)
# -------------------------
duplicados = random.sample(datos, 20)

for registro in duplicados:
    datos.append(registro)

# -------------------------
# GUARDAR JSON
# -------------------------
with open(
    "ventas_farmacia.json",
    "w",
    encoding="utf-8"
) as archivo:

    json.dump(
        datos,
        archivo,
        indent=4,
        ensure_ascii=False
    )

print(f"Dataset generado con {len(datos)} registros.")
print("Archivo creado: ventas_farmacia.json")