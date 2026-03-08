import pandas as pd

archivo = input("Enter CSV file name: ")

df = pd.read_csv(archivo)

print("\n----- ORIGINAL DATA -----")
print(df)

# limpiar nombres
df["nombre"] = df["nombre"].str.strip()
df["nombre"] = df["nombre"].str.title()

# eliminar duplicados
df = df.drop_duplicates()

# llenar emails vacíos
df["email"] = df["email"].fillna("NA")

# guardar archivo limpio
archivo_salida = "cleaned_" + archivo
df.to_csv(archivo_salida, index=False)

print("\n----- CLEANED DATA -----")
print(df)

print("\nClean file generated:", archivo_salida)