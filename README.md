# Pörssisähkö vai kiinteä hinta ensimmäiseen yksiöön?

Mietin, kumpi sähkösopimus kannattaisi valita, kun muuttaa ensimmäistä kertaa yksiöön. Vertasin vuoden 2026 pörssihintoja kiinteään hintaan (1.1.–17.12.) ja selvitin, miten pakkanen ja tuuli näkyvät pörssihinnassa.

## Lyhyt vastaus

| Vaihtoehto | Energian hinta (snt/kWh) |
|---|---|
| Pörssisähkö 2026: keskihinta 7,58 + marginaali 0,65 | noin 8,23 |
| Kiinteä 24 kk, halvin | 10,09 |
| Kiinteä 12 kk, halvin | 11,29 |

Näillä luvuilla pörssisähkö olisi ollut vuonna 2026 halvempi. Jos kulutus on esimerkiksi 2 000 kWh vuodessa, ero on noin 37–61 euroa.

**Riski on talvessa:** tammikuun pörssikeskihinta oli 14,7 ja helmikuun 17,2 snt/kWh (ilman marginaalia). Pörssisähkö sopii, jos kalliita kuukausia kestää ja kulutusta voi tarvittaessa siirtää. Kiinteä sopii, jos haluaa ennustettavan laskun.

Huomioitavaa:

- Kiinteät hinnat ja marginaali (mediaani) ovat joulukuun 2026 tarjouksista ([vertailut.com](https://vertailut.com/sahkon-hintavertailu/hintakatsaus/)), eivät vuoden alun tarjouksista.
- Laskelma olettaa, että sähköä kuluu joka tunti saman verran.
- Kuukausimaksut eivät ole mukana (mediaani noin 5,90 €/kk, vaihtelee sopimuksittain).
- Vuosi 2026 ei kerro, mitä vuonna 2027 tapahtuu.

## Miten sää näkyy hinnassa?

Pakkasella sähkö oli selvästi kalliimpaa ja tuulisella säällä halvempaa.

![Keskihinta lämpötila- ja tuuliryhmittäin](keskihinnat.png)

## Havainnot

1. **Yö ja päivä:** yöllä (klo 22–07) keskihinta oli 5,69 ja päivällä 8,52 snt/kWh. Todennäköinen syy on pienempi kulutus yöllä, mutta kulutusta ei tässä tutkittu.
2. **Pakkanen:** alle −10 °C:ssa keskihinta oli 20,32, välillä −10…0 °C 13,40 ja vähintään 0 °C:ssa 5,50 snt/kWh.
3. **Tuuli:** alle 2 m/s keskihinta oli 9,94, välillä 2–5 m/s 7,86 ja vähintään 5 m/s 4,90 snt/kWh.

## Näkyykö tuuli myös pakkasella?

Pelkät pakkastunnit (alle 0 °C):

| Tuuli | Tunteja | Keskihinta (snt/kWh) |
|---|---|---|
| alle 2 m/s | 259 | 16,13 |
| 2–5 m/s | 999 | 17,11 |
| vähintään 5 m/s | 289 | 9,89 |

Kova tuuli näkyi halvempana hintana myös pakkasella. Heikon ja kohtalaisen tuulen välillä järjestys ei kuitenkaan ollut odotettu.

## Näin vertasin

1. Hain sähkön hinnat ja säätiedot netistä.
2. Hinnoista poimittiin vuosi 2026 ja niistä laskettiin tuntikeskiarvot.
3. Hinnat ja sää yhdistettiin tunti kerrallaan (7987 tuntia).
4. Tunnit jaettiin ryhmiin ja ryhmille laskettiin keskihinnat.

## Mitä tästä voi päätellä

Sää ja hinta liittyvät selvästi toisiinsa, joten sääennusteesta voi saada vihjeen siitä, milloin sähkö on kallista. Tulokset eivät kuitenkaan todista, että sää yksin aiheuttaa erot.

## Rajoitukset

- Sää on mitattu vain Helsingin Kaisaniemessä, vaikka tuulivoimaa tuotetaan muualla.
- Pakkaset osuvat talveen, jolloin hintaan voi vaikuttaa muukin.
- 436 hintatunnilta puuttuu säätieto: 412 tunnilta säädatasta puuttuu lämpötila tai tuuli (merkitty "-"), ja viimeiset 24 tuntia ovat säätiedoston ulkopuolella. Pisimmät katkot ovat loka- ja marraskuussa.
- Mukana on vain yksi vuosi.

## Kaikki tunnit

![Hinta, lämpötila ja tuuli tunneittain](sahko_saa_2026.png)

Y-akseli on rajattu 45 snt/kWh:iin, joten kalleimmat piikit eivät näy.

## Lähteet ja tekijä

- Hinnat: [porssisahko.net](https://porssisahko.net) (ALV mukana)
- Sää: Ilmatieteen laitos, Helsinki Kaisaniemi
- Valitsin aiheen ja hain datan. Koodi on tehty tekoälyn avulla.

## Koodit

1. `vuosi2026.py` poimii vuoden 2026 hinnat ja laskee tuntikeskiarvot.
2. `analyysi.py` piirtää tuntikohtaiset hajontakuvaajat.
3. `pylvaat.py` piirtää pylväskuvaajan ja laskee pakkastuntien tuulivertailun.
