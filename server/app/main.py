# from fastapi import FastAPI
# from sqlalchemy import text

# from app.db.database import engine
# from app.db.base import Base

# app = FastAPI()

# Base.metadata.create_all(bind=engine)


# @app.get("/")
# def home():
#     return {"message": "AI Interview Platform Backend Running"}


# @app.get("/test-db")
# def test_db():
#     try:
#         with engine.connect() as connection:
#             connection.execute(text("SELECT 1"))
#         return {"message": "Database connected successfully"}

#     except Exception as e:
#         return {"error": str(e)}


from fastapi import FastAPI

from app.api.v1.api import api_router

app = FastAPI()

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def home():
    return {"message": "AI Interview Platform Backend Running"}


@app.get("/health")
def health_check():
    return {"status": "running"}
