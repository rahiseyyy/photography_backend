from fastapi import FastAPI
from database.db import engine, Base

from routers.auth import router as auth_router
from routers.pages import router as pages_router
from routers.photos import router as photos_router
from routers.contact import router as contact_router
from routers.admin import router as admin_router



app = FastAPI(title="Photography Website Backend")
Base.metadata.create_all(bind=engine)

app.include_router(pages_router)
app.include_router(auth_router)
app.include_router(photos_router)
app.include_router(contact_router)
app.include_router(admin_router)
