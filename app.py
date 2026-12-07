from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

from monitor import adatbazis_letrehozasa, random_meres, adat_mentese, MERESEK_SZAMA, MERESI_IDO

BASE_DIR = Path(__file__).resolve().parent

@asynccontextmanager
async def lifespan(app):
    adatbazis_letrehozasa()
    yield

app = FastAPI(lifespan=lifespan)
app.mount('/static', StaticFiles(directory=BASE_DIR / 'static'), name='static')

@app.get('/')
def index():
    return FileResponse(BASE_DIR / 'index.html')

@app.get('/api/beallitasok')
def beallitasok():
    return {'meresek_szama': MERESEK_SZAMA, 'meresi_ido_ms': int(MERESI_IDO * 1000)}

@app.post('/api/meres')
def meres():
    idopont = datetime.now(ZoneInfo('Europe/Bucharest')).isoformat(timespec='milliseconds')
    homerseklet, paratartalom = random_meres()
    adat_mentese(idopont, homerseklet, paratartalom)
    return {'idopont': idopont, 'homerseklet': homerseklet, 'paratartalom': paratartalom}

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)
