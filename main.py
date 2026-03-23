from fastapi import FastAPI
from student.controller import router
app=FastAPI()
app.include_router(router)
