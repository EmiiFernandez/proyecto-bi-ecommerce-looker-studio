# Business Intelligence para un e-commerce en Looker Studio

Proyecto integrador de un curso de Business Intelligence: calidad de datos, preparación en Google Sheets, dashboard en Looker Studio y storytelling sobre las ventas 2024 de un e-commerce. 

**Herramientas:** Google Sheets · Looker Studio · Python (pandas) para la verificación

**[Ver el dashboard en Looker Studio](https://lookerstudio.google.com/reporting/495f1084-597b-4651-9dfc-7c9f955bd3ed)**

## Problema

Un e-commerce quería entender cómo le fue en 2024: cuánto vendió, a cuántos clientes, qué productos salen más y cómo pagan sus clientes. El trabajo iba desde revisar la calidad de los datos hasta presentar los resultados en un dashboard.

## Datos

- Registro de ventas de 2024 provisto por el curso: 3.000 registros de venta después de la limpieza (2.523 completas, 467 pendientes y 10 canceladas), del 31/01/2024 al 30/12/2024.
- Columnas: ID de venta, fecha, cliente, producto, cantidad, medio de pago y estado (completa, pendiente o cancelada), más una tabla auxiliar con los 5 medios de pago.
- El dataset no tiene precios, así que se mide en ventas (transacciones) y unidades, no en montos.
- `data/ventas_2024.csv` es la hoja `ventas` del Excel de la Etapa 2, exportada para poder reproducir los KPIs con código.

## Método

El proyecto se hizo en cuatro etapas; cada entregable está en `docs/`.

1. **Fundamentos y calidad de datos.** Armé un checklist de calidad en Google Forms y lo apliqué al dataset: había IDs de venta vacíos, filas duplicadas y fechas con formatos distintos (4/12/2024 y 04/12/2024). También incluye un caso de estudio sobre ética de datos en e-commerce y tres fuentes públicas de datos del sector (CACE, Statista, Wuala).
2. **Preparación y análisis.** En Google Sheets normalicé las fechas, crucé los medios de pago con `VLOOKUP` y calculé ventas por mes, media, mediana, moda y desvío de unidades, y compras por cliente.
3. **Dashboard.** Elegí cada gráfico según la pregunta: líneas para la evolución mensual, torta para los medios de pago, tabla para los productos más vendidos. Además hice una versión optimizada: reemplacé el treemap de compra promedio por cliente por un top 10, que se lee mejor.
4. **Storytelling.** Presentación de los hallazgos a partir del dashboard.
5. **Verificación.** `verificar_kpis.py` recalcula en pandas cada KPI desde el CSV.

## Resultados

**Definición:** solo cuenta como venta la que está completa. Las pendientes y las canceladas son ventas perdidas para la empresa.

| Indicador | Valor |
|---|---|
| Ventas completas | 2.523 |
| Ventas perdidas (pendientes + canceladas) | 477 (15,9 %) |
| Unidades vendidas | 8.834 |
| Unidades promedio por venta | 3,50 |
| Clientes distintos | 326 |
| Productos distintos | 38 |

- **Ventas perdidas:** 477 de los 3.000 registros (15,9 %) no se concretaron: 467 quedaron pendientes y 10 se cancelaron, con 1.607 unidades.
- **Evolución mensual:** de febrero a diciembre las ventas completas se mueven entre 210 y 263 por mes. Junio es el mes con más actividad: 263 ventas y 905 unidades. Enero aparece muy bajo solo porque los datos arrancan el 31 de enero; no es una caída de ventas.
- **Medios de pago:** Mercado Pago 28,9 %, transferencia 25,2 %, efectivo 18,5 %, tarjeta de débito 18,4 % y tarjeta de crédito 8,9 %.
- **Productos:** los que más unidades venden son el 27 (330), el 26 (313) y el 29 (310).

<img src="images/dashboard.png" alt="Dashboard del proyecto en Looker Studio con los KPIs corregidos" width="700"/>

### Errores detectados en una revisión y corregidos en el dashboard

Antes de empezar a postularme, le pedí a Claude (una IA de Anthropic) que revisara cada uno de mis proyectos. Al recalcular los KPIs con Python, encontró cuatro indicadores que no coincidían con los datos. Los corregí en el dashboard:

| KPI original | Qué calculaba | Corrección |
|---|---|---|
| Ventas totales: 10.441 | Suma de unidades (`SUM(Cantidad)`) | Renombrado a "Unidades vendidas" y agregué "Ventas" con el recuento distinto de `ID_Venta` (3.000) |
| Productos vendidos: 59.006 | Suma de los ID de producto (`SUM(ID_Producto)`) | Recuento distinto de `ID_Producto` (38) |
| Clientes: 307 | `ID_Cliente` usado como dimensión | Métrica con recuento distinto de `ID_Cliente` (326) |
| Torta de medios de pago | Suma de los ID de venta (`SUM(ID_Venta)`) por medio de pago | Recuento distinto de `ID_Venta`: ahora muestra el % de ventas de cada medio |

Después se definió que solo cuentan las ventas completas, por eso los resultados de arriba son distintos de estos valores.

Con esas correcciones, los KPIs, la tabla de productos y la torta del dashboard coincidieron con los datos. La lección que me llevo: todo KPI de un dashboard tiene que poder reproducirse desde los datos crudos.

## Cómo ejecutarlo

Para ver el dashboard alcanza con el link de arriba. Para reproducir los KPIs:

```bash
git clone https://github.com/EmiiFernandez/proyecto-bi-ecommerce-looker-studio.git
cd proyecto-bi-ecommerce-looker-studio
pip install -r requirements.txt
python verificar_kpis.py
```

## Estructura del repo

```
proyecto-bi-ecommerce-looker-studio/
├── data/
│   └── ventas_2024.csv                          # ventas limpias (3.000 filas)
├── docs/
│   ├── etapa1_fundamentos_calidad_datos.pdf     # checklist de calidad, ética y fuentes
│   ├── etapa2_preparacion_analisis_datos.xlsx   # preparación y análisis en Sheets
│   ├── etapa3_dashboards_visualizacion.pdf      # elección de gráficos
│   └── etapa4_storytelling.pdf                  # presentación final
├── images/
│   └── dashboard.png                            # captura del dashboard corregido
├── verificar_kpis.py                            # recalcula los KPIs del dashboard
├── requirements.txt
└── LICENSE
```

## Próximos pasos

- Actualizar el dashboard para que cuente solo las ventas completas y muestre las ventas perdidas.
- Hacer la limpieza de la Etapa 2 en SQL o pandas para que todo el proceso sea reproducible, no solo la verificación.
- Si se suman precios al dataset, medir facturación y ticket promedio.

---

Emilia Fernández · [LinkedIn](https://www.linkedin.com/in/emiliafernandez) · Licencia MIT
