# Excel Sales Analyzer

Herramienta para procesar y analizar reportes de ventas de productos desde archivos Excel.

## Características

- ✅ Lectura de archivos Excel (.xlsx)
- ✅ Limpieza automática de datos (formato decimal con comas)
- ✅ Eliminación de columnas innecesarias
- ✅ Procesamiento de notas de crédito (folios NC-)
- ✅ Filtrado de vendedores específicos
- ✅ Conversión de tipos de datos
- ✅ Creación de columna "Tipo Doc"

## Instalación

1. Clona el repositorio:
```bash
git clone git@github.com:JuanCoria89/excel-sales-analyzer.git
cd excel-sales-analyzer
```

2. Crea un entorno virtual:
```bash
python -m venv env
source env/bin/activate  # En Windows: env\Scripts\activate
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Coloca tu archivo Excel en la carpeta del proyecto
2. Actualiza el nombre del archivo en `read_excel.py` si es necesario
3. Ejecuta el script:

```bash
python read_excel.py
```

## Funcionalidades

### Limpieza de Datos
- Convierte formato decimal de comas a puntos (10,00 → 10)
- Convierte columna Cantidad a enteros
- Maneja valores no numéricos automáticamente

### Procesamiento de Notas de Crédito
- Detecta folios que empiecen con "NC-"
- Convierte a negativos: Cantidad, Ganancia y Total (solo si son positivos)
- Preserva valores ya negativos

### Filtrado
- Excluye vendedores específicos (configurables en `constants.py`)
- Elimina columnas innecesarias automáticamente

### Columnas Procesadas
- **Mantiene**: Descripción, Precio unitario con Iva, Costo unitario con Iva, Cantidad por Caja, Fecha, Folio, Vendedor, Cantidad, Monto Neto, Ganancia, Total
- **Crea**: Tipo Doc (primeros 2 caracteres del folio)
- **Elimina**: Código, Proveedor, Marca, Afecta A, Afectado Por, Ticket Caja, Cliente, Costo, % Utilidad, Impuesto, Tipo Desc. Item, Descuento Item, Glosa, Código Giro, Giro

## Configuración

Edita `constants.py` para personalizar:

```python
# Vendedores a excluir del análisis
SALES_MAN_EXCLUDE = [
    'VENTA UNITARIA',
    'FACTURAS DE CAJAS SEPTIEMBRE 2025',
    'BANDEJAS',
    'FACTURAS DE PUBLICIDAD'
]

# Columnas a eliminar del Excel
COLUMNS_TO_DROP = [
    'Código',
    'Proveedor',
    # ... más columnas
]
```

## Estructura del Proyecto

```
excel-sales-analyzer/
├── read_excel.py          # Script principal
├── constants.py           # Configuraciones
├── requirements.txt       # Dependencias
└── README.md             # Este archivo
```

## Dependencias

- `pandas >= 2.0.0` - Manipulación de datos
- `openpyxl >= 3.1.0` - Lectura de archivos Excel


