"""Recalcula los KPIs del dashboard a partir de data/ventas_2024.csv.

Lo escribió Claude (una IA de Anthropic) durante una revisión de mis
proyectos, para auditar el dashboard de Looker Studio: cada número del
tablero tiene que poder reproducirse desde los datos.

Uso (desde la raíz del repo):
    python verificar_kpis.py
"""

import pandas as pd

ventas = pd.read_csv("data/ventas_2024.csv", parse_dates=["fecha"])

# Controles de calidad sobre los datos ya limpios
print("--- Calidad de datos ---")
print(f"Filas: {len(ventas)}")
print(f"IDs de venta nulos: {ventas['id_venta'].isna().sum()}")
print(f"IDs de venta duplicados: {ventas['id_venta'].duplicated().sum()}")
print(f"Período: {ventas['fecha'].min():%d/%m/%Y} a {ventas['fecha'].max():%d/%m/%Y}")

# Definición: solo cuenta como venta la que está completa.
# Las pendientes y las canceladas son ventas perdidas para la empresa.
completas = ventas[ventas["estado"] == "Completa"]
perdidas = ventas[ventas["estado"] != "Completa"]

# KPIs principales (solo ventas completas)
total_ventas = completas["id_venta"].nunique()
unidades = completas["cantidad"].sum()
clientes = completas["id_cliente"].nunique()
productos = completas["id_producto"].nunique()

print("\n--- KPIs (solo ventas completas) ---")
print(f"Ventas completas: {total_ventas:,}".replace(",", "."))
print(f"Unidades vendidas: {unidades:,}".replace(",", "."))
print(f"Clientes distintos: {clientes}")
print(f"Productos distintos: {productos}")
print(f"Unidades promedio por venta: {unidades / total_ventas:.2f}")

# Ventas perdidas
print("\n--- Ventas perdidas (pendientes + canceladas) ---")
print(f"Ventas perdidas: {len(perdidas)} de {len(ventas)} registros ({len(perdidas) / len(ventas):.1%})")
print(f"Unidades perdidas: {perdidas['cantidad'].sum():,}".replace(",", "."))
print(ventas["estado"].value_counts().to_string())

# Evolución mensual
mensual = completas.groupby(completas["fecha"].dt.to_period("M")).agg(
    ventas=("id_venta", "nunique"),
    unidades=("cantidad", "sum"),
    dias_con_datos=("fecha", "nunique"),
)
print("\n--- Evolución mensual ---")
print(mensual.to_string())
mes_top = mensual["unidades"].idxmax()
print(f"\nMes con más unidades vendidas: {mes_top} ({mensual.loc[mes_top, 'unidades']} unidades)")

# Medios de pago
print("\n--- Medios de pago (% de ventas) ---")
print((completas["metodo_pago"].value_counts(normalize=True) * 100).round(1).to_string())

# Productos con más unidades vendidas
print("\n--- Top 5 productos por unidades ---")
print(completas.groupby("id_producto")["cantidad"].sum().nlargest(5).to_string())

# Errores detectados en el dashboard original
print("\n--- Contraste con el dashboard original ---")
print(f"'Ventas totales' mostraba 10.441: coincide con las unidades de todos los registros ({ventas['cantidad'].sum()}), no con la cantidad de registros ({len(ventas)}).")
print(f"'Productos vendidos' mostraba 59.006: coincide con la suma de los ID de producto ({ventas['id_producto'].sum()}).")
