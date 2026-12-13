# Backend-kurssi
SAMKin backend-kurssin materiaalit ja harjoitukset.

## Sovellusten käynnistäminen

Harjoitusten työstöprojektin kenkä-API:

```powershell
python -m uvicorn harjoitukset.app.main:app --reload
```

Loppuharjoituksen kirja-API:

```powershell
python -m uvicorn loppuharjoitus.app.main:app --reload --port 8001
```

## Viikko 7 – reitit ja tietokantatoiminnot

Käynnistä sovellukset projektin juuresta eri terminaaleissa. Tiedot ovat muistissa ja palautuvat alkutilaan käynnistyksen yhteydessä.

| Sovellus | Swagger | Resurssit |
| --- | --- | --- |
| Harjoitukset | http://127.0.0.1:8000/docs | `/shoes`, `/manufacturers` |
| Loppuharjoitus | http://127.0.0.1:8001/docs | `/books`, `/authors` |

Molemmissa sovelluksissa `app/main.py` liittää reitit sovellukseen komennolla `include_router`.
Esimerkiksi `GET /authors/1` ohjautuu tiedostoon `routers/author.py`, jossa
`prefix="/authors"` ja `@router.get("/{author_id}")` muodostavat yhdessä polun.
`database/authors_crud.py` hakee kirjailijan muistista. Vastausmalli löytyy tiedostosta `database/models.py`.

1. Lisää kirjailija pyynnöllä `POST /authors` ja rungolla `{"name": "Minna Canth"}`.
2. Tarkista palautunut tunniste ja käytä sitä kirjan luonnissa, esimerkiksi `POST /books` ja `{"name": "Työmiehen vaimo", "author": 3}`.
3. Hae kirjat pyynnöllä `GET /books?author_id=3`. Kirjailijan omassa vastauksessa näkyvät vain nimi ja tunniste.

Valmistajan voi lisätä samalla tavalla pyynnöllä `POST /manufacturers` ja rungolla `{"name": "Asics"}`.
Kengissä valmistaja on merkkijono, joten haku toimii nimellä, esimerkiksi `GET /shoes?manufacturer=Hoka`.
Kaikki resurssit tukevat myös poistoa tunnisteella. Kirjailijan tai valmistajan poistaminen jättää kirjat ja kengät ennalleen.

Rakenteen pohjana ovat opettajan [kenkäesimerkki](https://gist.github.com/juhosa/6267772dec665c648fd691df031ef766) ja [kirjaesimerkki](https://gist.github.com/juhosa/b6dee97fcd7d723bf66b298e85b3948f).
