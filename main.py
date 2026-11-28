from fastapi import FastAPI

app = FastAPI(title="PubPython")


@app.get("/health")
async def health():
    return {"status": "ok"}
