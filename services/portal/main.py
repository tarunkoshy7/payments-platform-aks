from fastapi import FastAPI

app = FastAPI()


@app.get("/livez", include_in_schema=False)
async def livez() -> dict[str, str]:
    return {"status": "ok"}
