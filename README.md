# Backend-kurssi
SAMKin backend-kurssin materiaalit ja harjoitukset.

## Viikko 8 – SQLite ja SQLModel

Aja komennot projektin juuresta virtuaaliympäristössä (Python 3.11 tai uudempi).
Asenna riippuvuudet kerran ja käynnistä sovellukset eri terminaaleissa.

```powershell
python -m pip install -r requirements.txt
```

Harjoitusten työstöprojektin kenkä-API:

```powershell
python -m uvicorn harjoitukset.app.main:app --reload
```

Loppuharjoituksen kirja-API:

```powershell
python -m uvicorn loppuharjoitus.app.main:app --reload --port 8001
```

## Kokeile Swaggerissa

Tietokannat luodaan tyhjinä ensimmäisellä käynnistyskerralla. Tiedostot ovat
`loppuharjoitus/app/database/books.db` ja `harjoitukset/app/database/shoes.db`.
Ne säilyvät käynnistysten välillä samalla koneella ja jäävät Gitin ulkopuolelle.

### [Kirja-API](http://127.0.0.1:8001/docs)

1. Lisää kirjailija pyynnöllä `POST /authors` ja rungolla `{"name":"Minna Canth"}`.
2. Käytä vastauksen tunnistetta luvun 1 paikalla. Lähetä `POST /books` ja `{"name":"Työmiehen vaimo","author_id":1}`.
3. Hae kirjailijan kirjat pyynnöllä `GET /books?author_id=1`. Käynnistä palvelin uudelleen ja toista haku.
4. Vertaa vastauksia `GET /authors` ja `GET /authors/1`. Vain yksittäisen kirjailijan mukana tulevat kirjat. Vastaavasti `GET /books/{book_id}` näyttää kirjailijan tiedot.
5. Jos poistat kirjailijan, kirjat säilyvät ja niiden `author_id` saa arvon `null`.

Uutta kirjaa luotaessa kirjailijan täytyy löytyä kannasta. Viikon 7 kenttänimi
`author` toimii edelleen syötteessä. Käytä vastauksissa tunnisteena kenttää `author_id`.

### [Kenkä-API](http://127.0.0.1:8000/docs)

Lisää `POST /manufacturers` ja `{"name":"Hoka"}`, sitten `POST /shoes` ja
`{"model":"Speedgoat 5","manufacturer":"Hoka"}`. Kokeile `GET /shoes?manufacturer=Hoka`.
Valmistaja on kengässä edelleen tekstiä kuten luentoesimerkissä.

## Miten tallennus toimii?

Käynnistyksessä `lifespan` kutsuu funktiota `create_db()`, joka luo puuttuvat taulut.
Reitittimen `SessionDep` pyytää FastAPIa avaamaan istunnon pyynnön ajaksi.
Esimerkiksi `books_crud.py` muuntaa syötteen tietokantariviksi, lisää sen istuntoon
(`add`), vahvistaa muutoksen (`commit`) ja lukee tietokannan antaman tunnisteen (`refresh`).

Aja testit komennolla `python -m unittest -v test_viikko8`. Ne käyttävät väliaikaisia tietokantoja.

## Koodin lukeminen ja debuggaus

Repositoriossa on kolme erillistä API-sovellusta:

- `harjoitukset/app` sisältää kenkä- ja valmistaja-API:n.
- `loppuharjoitus/app` sisältää kirja- ja kirjailija-API:n.
- `harjoitukset/Bandapi` sisältää bändi- ja julkaisu-API:n.

Pyyntöä seuratessa aloita sovelluksen `main.py`-tiedostosta: se alustaa tietokannan
ja rekisteröi reitittimet. `routers`-kansion funktio vastaanottaa HTTP-pyynnön,
`database/*_crud.py` suorittaa tietokantaoperaation ja `database/models.py`
määrittelee syötteiden, taulujen ja vastausten rakenteet. Tietokantayhteys,
istunto ja tietokannan tiedostopolku löytyvät saman kansion `database.py`-tiedostosta.

Testit käyttävät väliaikaisia SQLite-tietokantoja, joten niiden ajaminen ei muuta
paikallisia harjoitustietoja. API-testit voi ajaa kaikki kerralla komennolla
`python -m unittest discover -v`.

Opettajan esimerkit ovat [luentosofta](https://gist.github.com/juhosa/3aa8cbbc0ac5427e04793cd9667b9bfa) ja [Kirja-API](https://gist.github.com/juhosa/657516a8648459eabe301bea004ef510).
