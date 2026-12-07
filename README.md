# Hőmérséklet- és páratartalom-monitor

A javított webes változat. Az eredeti portfólióoldal megmaradt, az Altium-projekt nem része ennek a javítócsomagnak.

## Indítás (Python 3.10+)

1. Csomagold ki a ZIP-et, és nyiss terminált a mappában.
2. Telepítsd a szükséges csomagokat: `python -m pip install -r requirements.txt`
3. Indítsd a helyi webszervert: `python app.py`
4. A böngészőben nyisd meg a http://127.0.0.1:8000 címet (ne közvetlenül az index.html fájlt).
5. Kattints a Szimuláció indítása gombra. A mérés 30 alkalommal, kb. másodpercenként frissül. A Leállítás gomb megszakítja a további méréseket.
6. A szerver leállítása: Ctrl+C a terminálban.

A mérések a `monitor_szimulacio.db` SQLite-adatbázisba kerülnek, a Python-fájlok mappájában. A grafikonok az aktuális futást mutatják; új indításkor kiürülnek, a korábbi adatok az adatbázisban megmaradnak. A böngésző kezdeményezi a méréseket, tehát a lap bezárása után nem folytatódik a szimuláció. A grafikonok külső JavaScript-könyvtár és internet nélkül működnek.

## Az eredeti notebook-változat opcionális használata

A `monitor.py` eredeti IPython/Matplotlib funkciói megmaradtak. Ehhez külön telepítsd: `python -m pip install pandas matplotlib ipython`. A weboldal futtatásához ezek nem szükségesek.

A FastAPI/Uvicorn szerver helyi demonstrációra készült, nem nyilvános, éles kiszolgálásra. A valós érzékelőt később a `random_meres()` helyett lehet integrálni.
