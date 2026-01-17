from fastapi import FastAPI
from routes.auth import router as auth_router
from routes.task import router as task_router
from database.db import Base, engine


app = FastAPI()

app.include_router(auth_router)
app.include_router(task_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"Hello": "World"}
