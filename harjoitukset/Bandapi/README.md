# Viikko 9 – BandAPI

Pohjana on [Juhon BandAPI-esimerkki](https://github.com/Juho-courses/backendohjelmointi-tvt/tree/main/harjoitukset/09-viikko). Sovellus toimii itsenäisesti kenkä- ja kirja-APIen rinnalla.

## Käynnistys

Aja komennot kurssirepon juuressa aktivoidussa virtuaaliympäristössä (Python 3.11 tai uudempi).

```powershell
python -m pip install -r harjoitukset/Bandapi/requirements.txt
python -m uvicorn harjoitukset.Bandapi.main:app --reload --port 8002
```

Avaa [Swagger UI](http://127.0.0.1:8002/docs). Ensimmäisellä käynnistyksellä syntyy tyhjä SQLite-tietokanta harjoitukset/Bandapi/bands.db. Tiedot säilyvät käynnistysten välillä.

## Kokeile Swaggerissa

Avaa reitti, valitse **Try it out**, täytä tiedot ja paina **Execute**.

1. Luo bändi pyynnöllä `POST /bands`. Perustamisvuoden voi jättää pois.

   ```json
   {"name": "Nightwish", "year_of_foundation": 1996}
   ```

2. Kopioi vastauksen id kenttään band_id ja lähetä `POST /publications`.

   ```json
   {"name": "Oceanborn", "release_year": 1998, "band_id": 1}
   ```

3. Kokeile alla olevia hakuja. Vaihda esimerkkien tunnisteet omiin tunnisteisiisi.

| Pyyntö | Tulos |
| --- | --- |
| GET /bands | Bändien tunnisteet ja nimet |
| GET /bands?band_name=Nightwish | Täsmälleen samannimiset bändit listana, kirjainkoko merkitsee |
| GET /bands/1 | Tunniste, nimi, perustamisvuosi ja julkaisut |
| GET /publications | Kaikki julkaisut bändien nimineen ja tunnisteineen |
| GET /publications/1 | Yksi julkaisu bänditietoineen |
| DELETE /publications/1 | Poistaa julkaisun ja palauttaa 204 ilman sisältöä |

Hae lopuksi sama bändi uudelleen. Poistettu julkaisu on kadonnut sen releases-listasta.

## Miten tietokantasuhde toimii?

Yhdellä bändillä voi olla monta julkaisua. Julkaisun vierasavain band_id viittaa bändin pääavaimeen id. SQLModelin Relationship mahdollistaa suhteen seuraamisen molempiin suuntiin. Bändiltä saadaan julkaisut lausekkeella `band.releases` ja julkaisulta bändin nimi lausekkeella `publication.band.name`.

Reitittimet määrittelevät HTTP-pyynnöt ja vastausmallit. Tietokantakyselyt löytyvät database-kansion crud-tiedostoista. FastAPI antaa joka pyynnölle oman tietokantaistunnon SessionDep-riippuvuudella.

## Testit

Aja repon juuresta `python -m unittest harjoitukset.Bandapi.test_api -v`. Testit käyttävät väliaikaista tietokantaa.

## Mistä koodi löytyy?

`main.py` alustaa tietokannan ja liittää reitittimet sovellukseen. `routers/`
muuntaa HTTP-pyynnöt kutsuiksi `database/`-kansion CRUD-funktioihin. CRUD-koodi
tekee kyselyt ja tallennukset, ja `models.py` määrittelee syötemallit,
tietokantataulut sekä vastauksissa palautettavat kentät. `database.py` määrittää
SQLite-tiedoston sijainnin ja pyyntökohtaisen istunnon. `test_api.py` käy API:n
läpi HTTP:n kautta erillisellä väliaikaisella kannalla.
