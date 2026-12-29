from fastapi import FastAPI
from pathlib import Path
import os

app = FastAPI(title='hi-api')

DATA_DIR = Path(os.getenv('DATA_DIR', 'data'))
COUNT_FILE = DATA_DIR / 'count.txt'

def read_count():
    if COUNT_FILE.exists():
        # with open(COUNT_FILE, 'r') as f:
        return int(COUNT_FILE.read_text())
    return 0

@app.get('/')
async def root():
    return {"message": "Hello World from the container"}

@app.get('/health')
async def health():
    return {"status": "healthy-2"}

@app.get('/count')
async def count():
    count = read_count()
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    new_count = read_count() + 1
    COUNT_FILE.write_text(str(new_count))
    return {"count": count, "stored_in": str(COUNT_FILE)}