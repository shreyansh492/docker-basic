from fastapi import FastAPI

app = FastAPI(title='hit-api')


@app.get('/')
async def root():
    return {"message": "Hello World from the container"}

@app.get('/health')
async def health():
    return {"status": "healthy"}