import pandas as pd
from constants import SALES_MAN_EXCLUDE, COLUMNS_TO_DROP

def main():
    archivo_excel = 'Reporte_ventas_productos_vendidos - 2025-09-26T092327.143.xlsx'
    
    try:
        print("Leyendo archivo Excel...")
        df = pd.read_excel(archivo_excel)
        df = delete_columns(df)
        df = clean_and_convert_column_to_int(df, 'Cantidad')
        df = apply_logic_to_columns(df, ['Cantidad', 'Ganancia', 'Total'])
        
        # TODO Madríaga acá creamos la columna Tipo Doc, por lo que entendí, es la unica que se crea
        df['Tipo Doc'] = df['Folio'].astype(str).str[:2]
        print("Columna Tipo Doc creada.")
        
        
        print("\nPrimeras 10 filas:")
        print(df.head(5))

        sellers_filter = get_sellers(df)
        for seller in sellers_filter:
            print(seller)
        
        
        # TODO Madríaga acá mostramos los folios que empiecen con NC- para verificar si está entregando bien la información
        print("\nFolios que empiecen con NC- (verificación):")
        folios_nc = df[df['Folio'].astype(str).str.startswith('NC-')]
        if not folios_nc.empty:
            print(folios_nc[['Folio', 'Cantidad', 'Ganancia', 'Total', 'Tipo Doc']].head(5))
            print(f"\nTotal de folios NC-: {len(folios_nc)}")
        else:
            print("No se encontraron folios que empiecen con NC-")
        return df
        
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{archivo_excel}'")
        return None
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        return None

def get_sellers(df: pd.DataFrame) -> list[str]:
    sellers = df['Vendedor'].unique()
    sellers_filter = [v for v in sellers if v not in SALES_MAN_EXCLUDE]
    print(f"\nTotal de vendedores únicos (filtrados): {len(sellers_filter)}")
    return sellers_filter

def delete_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop(columns=COLUMNS_TO_DROP, errors='ignore')
    print(f"Columnas después de eliminar: {len(df.columns)}")
    return df

def clean_and_convert_column_to_int(df: pd.DataFrame, column: str) -> pd.DataFrame:
    print(f"\nLimpiando y convirtiendo columna {column} a int")
    df[column] = df[column].astype(str).str.replace(',', '.')
    df[column] = pd.to_numeric(df[column], errors='raise').astype(int)
    return df

def apply_logic_to_columns(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    for column in columns:
        df[column] = df.apply(
            lambda row: row[column] * -1 if str(row['Folio'])[:2] == 'NC' and row[column] > 0 else row[column], 
            axis=1
        )
    return df

if __name__ == "__main__":
    datos = main()
