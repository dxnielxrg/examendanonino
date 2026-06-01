from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, avg, round, desc

# =====================================
# CREAR SESION SPARK
# =====================================

spark = SparkSession.builder \
    .appName("AnalisisFarmacia") \
    .getOrCreate()

# =====================================
# LEER JSON
# =====================================

df = spark.read \
    .option("multiLine", "true") \
    .json("ventas_farmacia.json")

print("\n===== SCHEMA ORIGINAL =====")
df.printSchema()

print("\n===== PRIMEROS REGISTROS =====")
df.show(5, truncate=False)

# =====================================
# REGISTROS ORIGINALES
# =====================================

print("\n===== TOTAL DE REGISTROS ORIGINALES =====")
print(df.count())

# =====================================
# ELIMINAR DUPLICADOS
# =====================================

df = df.dropDuplicates()

print("\n===== TOTAL DESPUES DE ELIMINAR DUPLICADOS =====")
print(df.count())

# =====================================
# LIMPIAR NULOS
# =====================================

df = df.fillna({
    "metodo_pago": "Desconocido",
    "incidencia": "Sin registro",
    "descuento": 0,
    "satisfaccion": 0
})

# =====================================
# CORREGIR ERRORES DE CAPTURA
# =====================================

df = df.replace(
    "Paracetmol",
    "Paracetamol",
    subset=["producto"]
)

df = df.replace(
    "Medicamntos",
    "Medicamentos",
    subset=["categoria"]
)

df = df.replace(
    "Tarjta",
    "Tarjeta",
    subset=["metodo_pago"]
)

# =====================================
# ELIMINAR PRECIOS INVALIDOS
# =====================================

df = df.filter(col("precio") > 0)

# =====================================
# CREAR METRICA DE INGRESOS
# =====================================

df = df.withColumn(
    "ingreso_total",
    col("precio") * col("cantidad")
)

print("\n===== DATOS LIMPIOS =====")
df.show(5, truncate=False)

# =====================================
# TOP 10 PRODUCTOS MAS VENDIDOS
# =====================================

print("\n===== TOP 10 PRODUCTOS MAS VENDIDOS =====")

df.groupBy("producto") \
    .agg(
        sum("cantidad").alias("total_vendido")
    ) \
    .orderBy(desc("total_vendido")) \
    .show(10, truncate=False)

# =====================================
# REGION CON MAYORES INGRESOS
# =====================================

print("\n===== REGION CON MAYORES INGRESOS =====")

df.groupBy("region") \
    .agg(
        round(
            sum("ingreso_total"),
            2
        ).alias("ingresos")
    ) \
    .orderBy(desc("ingresos")) \
    .show(truncate=False)

# =====================================
# METODO DE PAGO MAS UTILIZADO
# =====================================

print("\n===== METODO DE PAGO MAS UTILIZADO =====")

df.groupBy("metodo_pago") \
    .count() \
    .orderBy(desc("count")) \
    .show(truncate=False)

# =====================================
# SATISFACCION PROMEDIO POR REGION
# =====================================

print("\n===== SATISFACCION PROMEDIO POR REGION =====")

df.groupBy("region") \
    .agg(
        round(
            avg("satisfaccion"),
            2
        ).alias("promedio_satisfaccion")
    ) \
    .orderBy(desc("promedio_satisfaccion")) \
    .show(truncate=False)

# =====================================
# SUCURSAL CON MAS INCIDENCIAS
# =====================================

print("\n===== SUCURSAL CON MAS INCIDENCIAS =====")

df.filter(
    col("incidencia") != "Ninguna"
) \
.groupBy("sucursal") \
.count() \
.orderBy(desc("count")) \
.show(truncate=False)

# =====================================
# DIAS CON MAYORES VENTAS
# =====================================

print("\n===== DIAS CON MAYORES VENTAS =====")

df.groupBy("fecha") \
    .agg(
        round(
            sum("ingreso_total"),
            2
        ).alias("ventas_totales")
    ) \
    .orderBy(desc("ventas_totales")) \
    .show(10, truncate=False)

# =====================================
# GUARDAR RESULTADO LIMPIO
# =====================================

df.write \
    .mode("overwrite") \
    .json("resultado_limpio")

print("\n===== PROCESO FINALIZADO =====")

spark.stop()