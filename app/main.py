from fastapi import FastAPI
from app.api.v1.routers.books import router

import sys

app = FastAPI()

app.include_router(router=router)