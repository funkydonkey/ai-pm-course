from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, HTMLResponse

STATIC = Path(__file__).resolve().parent / "static"

app = FastAPI(title="AI PM Course")


@app.get("/")
async def root():
    return FileResponse(STATIC / "index.html")


@app.get("/module/{module_id}")
async def module_page(module_id: int):
    path = STATIC / f"module-{module_id}.html"
    if not path.exists():
        return HTMLResponse("Модуль не найден", status_code=404)
    return FileResponse(path)


app.mount("/static", StaticFiles(directory=str(STATIC)), name="static")
