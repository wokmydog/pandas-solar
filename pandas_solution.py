import pandas as pd

df = pd.read_csv('physics_solar_panel_lab_dataset.csv')

print(df.head(5))
print(df.info())

rows, cols = df.shape
print("Řádky:", rows)
print("Sloupce:", cols)

num_cols = ["lamp_distance_cm", "temperature_c", "voltage_v", "current_a", "light_intensity_lux"]
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

df.loc[df["lamp_distance_cm"] < 0, "lamp_distance_cm"] = None
df.loc[df["power_w"] < 0, "power_w"] = None
df.loc[df["angle_deg"] > 90, "angle_deg"] = None

for col in df.columns:
    if df[col].dtype in ["float64", "int64"]:
        df[col].fillna(df[col].median, inplace=True)
    else:
        df[col].fillna(df[col].mode()[0], inplace=True)

df = df.drop_duplicates()