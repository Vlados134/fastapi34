from fastapi import FastAPI

app = FastAPI(title="Simple API")


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Hello from FastAPI"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}