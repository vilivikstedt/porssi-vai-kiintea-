import pandas as pd

# 1. Lue Excel-tiedosto sisään (skiprows=4 hyppää rivit 1-4 yli)
df = pd.read_excel('sahkon-hinta2026xlsx', skiprows=4)

# 2. Siivotaan sarakkeiden nimet ja muunnetaan aika datetime-muotoon
df['Aika (UTC)'] = pd.to_datetime(df['Aika (UTC)'])

# 3. Suodata mukaan vain vuoden 2026 rivit
df_2026 = df[df['Aika (UTC)'].dt.year == 2026].copy()

# 4. Tiivistä 15 min hinnat tuntikeskiarvoiksi
df_2026_tunti = (
    df_2026.set_index('Aika (UTC)')
    .resample('h')['Hinta (snt/kWh)']
    .mean()
    .reset_index()
)

# 5. Tarkista lopputulos ja tallenna siistinä CSV:nä
print(df_2026_tunti.head())
print(f"Tunteja yhteensä vuonna 2026: {len(df_2026_tunti)}")

df_2026_tunti.to_csv('porssisahko_2026_tunti.csv', index=False, sep=';')