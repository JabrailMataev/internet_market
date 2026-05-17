import os
from fastapi import FastAPI
from sqlalchemy import create_engine, text

if os.path.exists("/.dockerenv"):
    DATABASE_URL = "postgresql://myuser:mypassword@db:5432/mydb"
else:
    DATABASE_URL = "sqlite:///db.sqlite3"

engine = create_engine(DATABASE_URL)

app = FastAPI(title="Internet Market API")

@app.get("/")
def root():
    return {"message": "Welcome to Internet Market API"} 

@app.get("/products")
def get_products():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT id, name, price FROM closer_market_app_product"))
        return [{"id": row[0], "name": row[1], "price": row[2]} for row in result]