import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

FILES = {
    2022: "accidentes_2022.xlsx",
    2023: "accidentes_2023.xlsx",
    2024: "accidentes_2024.xlsx",
    2025: "accidentes_2025.xlsx",
}

def load_year(year: int) -> pd.DataFrame:
    path = RAW / FILES[year]
    xl = pd.ExcelFile(path)
    print(f"{year}: hojas = {xl.sheet_names}")
    df = xl.parse(xl.sheet_names[0])      # primera hoja
    # Limpia espacios en los nombres de columna
    df.columns = [str(c).strip() for c in df.columns]
    df["anio_fichero"] = year
    print(f"{year}: {df.shape[0]:,} filas, {df.shape[1]} columnas")
    return df

frames = [load_year(y) for y in FILES]

# Comprobar que las columnas coinciden entre años
sets = [set(f.columns) for f in frames]
comunes = set.intersection(*sets)
todas = set.union(*sets)
print("\nColumnas comunes:", len(comunes))
if todas - comunes:
    print("ATENCIÓN, columnas que no están en todos los años:")
    for y, f in zip(FILES, frames):
        print(f"  {y}: solo en este año ->", sorted(set(f.columns) - comunes))

# Unir (las columnas que falten en algún año quedarán vacías)
df = pd.concat(frames, ignore_index=True)
print("\nTotal:", df.shape)

# Guardar un CSV que Excel abre bien (acentos incluidos)
df.to_csv(OUT / "accidentes_2022_2025.csv", index=False, encoding="utf-8-sig")
print("Guardado en", OUT / "accidentes_2022_2025.csv")