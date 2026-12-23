from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Service Catalogue")

# Data lives in memory, so it is lost when the app restarts.
services: dict[str, str] = {}


class Service(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    owner: str = Field(min_length=1, max_length=50)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/services", status_code=201)
def create_service(service: Service):
    if service.name in services:
        raise HTTPException(status_code=409, detail="Service already exists")
    services[service.name] = service.owner
    return service


@app.get("/services/{name}")
def get_service(name: str):
    if name not in services:
        raise HTTPException(status_code=404, detail="Service not found")
    return {"name": name, "owner": services[name]}