from fastapi import FastAPI
from databricks import sql
import os

app = FastAPI()

HOST = os.getenv("DATABRICKS_HOST")
HTTP_PATH = os.getenv("DATABRICKS_HTTP_PATH")
TOKEN = os.getenv("DATABRICKS_TOKEN")

def get_specialist(question):
    with sql.connect(
        server_hostname=HOST,
        http_path=HTTP_PATH,
        access_token=TOKEN
    ) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT specialist_id, knowledge_path
            FROM s_revman.db_alvintse.ai_specialist_registry
            WHERE active_flag = true
        """)
        rows = cursor.fetchall()

    q = question.lower()

    for r in rows:
        if "fare" in q or "pipeline" in q:
            return r

    return rows[0]

@app.post("/route-question")
def route_question(data: dict):
    question = data["question"]

    specialist = get_specialist(question)

    return {
        "specialist_id": specialist[0],
        "answer": f"Routed to {specialist[0]}",
        "confidence": 0.8
    }