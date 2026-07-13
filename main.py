from fastapi import FastAPI
from my_fastapi_project.app.routers.product import router
from my_fastapi_project.app.database import Base, engine
Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(router)



