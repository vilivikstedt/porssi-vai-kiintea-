# Pylväskuvaaja: keskihinta lämpötila- ja tuuliryhmittäin
import pandas as pd
import matplotlib.pyplot as plt

sahko = pd.read_csv('porssisahko_2026_tunti.csv', sep=';')
sahko['Aika (UTC)'] = pd.to_datetime(sahko['Aika (UTC)'], utc=True)

saa = pd.read_csv('saa_2026.csv')
aika = saa[['Vuosi', 'Kuukausi', 'Päivä']].astype(str).agg('-'.join, axis=1) + ' ' + saa['Aika [Paikallinen aika]']
saa['Aika (UTC)'] = (pd.to_datetime(aika)
                     .dt.tz_localize('Europe/Helsinki', ambiguous='infer', nonexistent='shift_forward')
                     .dt.tz_convert('UTC'))

df = sahko.merge(saa, on='Aika (UTC)')
lampo = pd.to_numeric(df['Lämpötilan keskiarvo [°C]'], errors='coerce')
tuuli = pd.to_numeric(df['Keskituulen nopeus [m/s]'], errors='coerce')
mukana = lampo.notna() & tuuli.notna()
df, lampo, tuuli = df[mukana], lampo[mukana], tuuli[mukana]
hinta = df['Hinta (snt/kWh)']

lampo_ryhmat = {'alle -10 °C': lampo < -10,
                '-10…0 °C': (lampo >= -10) & (lampo < 0),
                'vähintään 0 °C': lampo >= 0}
tuuli_ryhmat = {'alle 2 m/s': tuuli < 2,
                '2–5 m/s': (tuuli >= 2) & (tuuli < 5),
                'vähintään 5 m/s': tuuli >= 5}

fig, akselit = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)
for ax, ryhmat, otsikko in zip(akselit, [lampo_ryhmat, tuuli_ryhmat], ['Lämpötila', 'Tuuli']):
    keskiarvot = [hinta[r].mean() for r in ryhmat.values()]
    pylvaat = ax.bar(list(ryhmat), keskiarvot, color='steelblue')
    ax.bar_label(pylvaat, labels=[f'{k:.2f}'.replace('.', ',') for k in keskiarvot])
    ax.set_title(otsikko)
akselit[0].set_ylabel('Keskihinta (snt/kWh)')
fig.suptitle('Pörssisähkön keskihinta sään mukaan 2026')
plt.tight_layout()
plt.savefig('keskihinnat.png', dpi=150)

# Näkyykö tuulen vaikutus myös pelkillä pakkastunneilla?
for nimi, r in tuuli_ryhmat.items():
    valitut = r & (lampo < 0)
    print(nimi, valitut.sum(), round(hinta[valitut].mean(), 2))
