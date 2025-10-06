from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import mysql.connector
import pandas as pd

app = FastAPI()

# Enable CORS (important if frontend will call API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MySQL connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mancherster_United2025",
        database="psl_sa"
    )

# Allowed seasons mapping
valid_seasons = {
    "2022": "season2022",
    "2023": "season2023",
    "2024": "season2024"
}

@app.get("/")
def root():
    return {"message": "Football Data API is running!"}

@app.get("/season/{year}")
def get_season(year: int, limit: int = Query(100, ge=1), offset: int = Query(0, ge=0)):
    if str(year) not in valid_seasons:
        return {"error": "Invalid season year"}
    
    table_name = valid_seasons[str(year)]

    conn = get_connection()
    try:
        query = f"SELECT * FROM {table_name} LIMIT {limit} OFFSET {offset}"
        df = pd.read_sql(query, conn)
    finally:
        conn.close()
    
    return df.to_dict(orient="records")
