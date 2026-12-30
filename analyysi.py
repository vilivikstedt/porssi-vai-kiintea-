import pandas as pd
import matplotlib.pyplot as plt

# 1. Lue pörssisähködata (UTC-ajassa)
sahko = pd.read_csv('porssisahko_2026_tunti.csv', sep=';')
sahko['Aika (UTC)'] = pd.to_datetime(sahko['Aika (UTC)'], utc=True)

# 2. Lue Ilmatieteen laitoksen säädata
saa = pd.read_csv('saa_2026.csv', sep=',')

# Rakennetaan aikaleima paikallisessa ajassa
saa['Aika_paikallinen'] = pd.to_datetime(
    saa[['Vuosi', 'Kuukausi', 'Päivä']].astype(str).agg('-'.join, axis=1) + ' ' + saa['Aika [Paikallinen aika]']
)

# Muunnetaan Suomen aika (Europe/Helsinki) -> UTC-ajaksi, jotta se osuu täsmälleen sähködatan kanssa yksiin
# (ambiguous='infer' ja nonexistent='shift_forward' hoitavat kesä-/talviajan siirrot siististi)
saa['Aika (UTC)'] = (
    saa['Aika_paikallinen']
    .dt.tz_localize('Europe/Helsinki', ambiguous='infer', nonexistent='shift_forward')
    .dt.tz_convert('UTC')
)

# 3. Yhdistä taulukot täsmälleen saman UTC-tunnin perusteella
df = pd.merge(sahko, saa, on='Aika (UTC)', how='inner')

# Pakotetaan sarakkeet oikeiksi desimaaliluvuiksi (virheelliset/tyhjät arvot muuttuvat NaN:iksi)
df['Lämpötilan keskiarvo [°C]'] = pd.to_numeric(df['Lämpötilan keskiarvo [°C]'], errors='coerce')
df['Keskituulen nopeus [m/s]'] = pd.to_numeric(df['Keskituulen nopeus [m/s]'], errors='coerce')
df['Hinta (snt/kWh)'] = pd.to_numeric(df['Hinta (snt/kWh)'], errors='coerce')

# Poistetaan rivit, joilta puuttuu jokin näistä arvoista
df = df.dropna(subset=['Lämpötilan keskiarvo [°C]', 'Keskituulen nopeus [m/s]', 'Hinta (snt/kWh)'])

print(f"Yhdistettyjä tunteja yhteensä: {len(df)}")
print(df[['Aika (UTC)', 'Hinta (snt/kWh)', 'Lämpötilan keskiarvo [°C]', 'Keskituulen nopeus [m/s]']].head())

# 4. Piirrä kuvaaja: Lämpötila vs. Pörssisähkön hinta
# --- 4. Lasketaan keskihinnat ja verrataan kiinteään sopimukseen ---
keskihinta = df['Hinta (snt/kWh)'].mean()
mediaani = df['Hinta (snt/kWh)'].median()
kiintea_hinta = 10.09  # halvin 24 kk kiinteä, vertailut.com joulukuussa 2026

# Lisätään sarake Suomen ajan tunnille (0-23), jotta voidaan verrata yötä ja päivää
df['Suomi_tunti'] = df['Aika (UTC)'].dt.tz_convert('Europe/Helsinki').dt.hour
yo_hinta = df[(df['Suomi_tunti'] >= 22) | (df['Suomi_tunti'] < 7)]['Hinta (snt/kWh)'].mean()
paiva_hinta = df[(df['Suomi_tunti'] >= 7) & (df['Suomi_tunti'] < 22)]['Hinta (snt/kWh)'].mean()

print("\n--- HINTAVERTAILU 2026 ---")
print(f"Pörssisähkön keskihinta: {keskihinta:.2f} snt/kWh")
print(f"Pörssisähkön mediaani:   {mediaani:.2f} snt/kWh")
print(f"Yötuntien keskihinta (klo 22-07):   {yo_hinta:.2f} snt/kWh")
print(f"Päivätuntien keskihinta (klo 07-22): {paiva_hinta:.2f} snt/kWh")
print(f"Ero kiinteään ({kiintea_hinta} snt/kWh): {keskihinta - kiintea_hinta:+.2f} snt/kWh")

# --- 5. Piirretään molemmat kuvaajat vierekkäin samaan ikkunaan ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6), sharey=True)

# Kuvaaja 1: Lämpötila vs. hinta
ax1.scatter(df['Lämpötilan keskiarvo [°C]'], df['Hinta (snt/kWh)'], alpha=0.15, s=10, color='steelblue', label='Tuntihinta')
ax1.axhline(kiintea_hinta, color='red', linestyle='--', linewidth=1.5, label=f'Kiinteä ({kiintea_hinta} snt/kWh)')

# Lasketaan ja piirretään lämpötilan pyöristetty keskiarvokäyrä (helppo lukea trendi!)
lampo_ka = df.groupby(df['Lämpötilan keskiarvo [°C]'].round())['Hinta (snt/kWh)'].mean()
ax1.plot(lampo_ka.index, lampo_ka.values, color='navy', linewidth=2.5, label='Keskihinta')

ax1.set_title('Pörssisähkön hinta vs. ulkolämpötila')
ax1.set_xlabel('Lämpötila (°C)')
ax1.set_ylabel('Sähkön hinta (snt/kWh)')
ax1.set_ylim(-2, 45)  # Rajataan pahimmat yksittäiset piikit, jotta päämassa näkyy selkeämmin
ax1.grid(True, alpha=0.4)
ax1.legend()

# Kuvaaja 2: Tuulen nopeus vs. hinta
ax2.scatter(df['Keskituulen nopeus [m/s]'], df['Hinta (snt/kWh)'], alpha=0.15, s=10, color='teal', label='Tuntihinta')
ax2.axhline(kiintea_hinta, color='red', linestyle='--', linewidth=1.5, label=f'Kiinteä ({kiintea_hinta} snt/kWh)')

# Tuulen nopeuden keskiarvokäyrä
tuuli_ka = df.groupby(df['Keskituulen nopeus [m/s]'].round())['Hinta (snt/kWh)'].mean()
ax2.plot(tuuli_ka.index, tuuli_ka.values, color='darkgreen', linewidth=2.5, label='Keskihinta')

ax2.set_title('Pörssisähkön hinta vs. tuulen nopeus')
ax2.set_xlabel('Keskituulen nopeus (m/s)')
ax2.grid(True, alpha=0.4)
ax2.legend()

plt.suptitle('Sääilmiöiden vaikutus pörssisähkön hintaan (Helsinki Kaisaniemi 2026)', fontsize=14)
plt.tight_layout()

# Tallennetaan kuvaaja suoraan PNG-kuvaksi portfoliota varten ja näytetään ruudulla
plt.savefig('sahko_saa_2026.png', dpi=200)
plt.show()