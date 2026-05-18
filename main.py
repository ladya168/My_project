from fastapi import FastAPI
from contextlib import asynccontextmanager
from DataBase import start_db, close_db
from router import router



@asynccontextmanager
async def lifespan(app: FastAPI):
    await close_db()
    print('Database clear')
    await start_db()
    print('Database started')
    yield


app = FastAPI(lifespan=lifespan, title="Store")

app.include_router(router)