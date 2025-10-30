from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

DATA_FILE = "data_employees.json"

class Employee(BaseModel):
    id: int
    imie: str
    pensja: float


def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


@app.get("/employees")
def get_all():
    return load_data()


@app.get("/employees/{emp_id}")
def get_one(emp_id: int):
    data = load_data()
    for emp in data:
        if emp["id"] == emp_id:
            return emp
    raise HTTPException(status_code=404, detail="Nie znaleziono pracownika")


@app.post("/employees")
def create(emp: Employee):
    data = load_data()
    data.append(emp.dict())
    save_data(data)
    return emp


@app.put("/employees/{emp_id}")
def update(emp_id: int, emp: Employee):
    data = load_data()
    for i, e in enumerate(data):
        if e["id"] == emp_id:
            data[i] = emp.dict()
            save_data(data)
            return emp
    raise HTTPException(status_code=404, detail="Nie znaleziono pracownika")


@app.delete("/employees/{emp_id}")
def delete(emp_id: int):
    data = load_data()
    for i, e in enumerate(data):
        if e["id"] == emp_id:
            data.pop(i)
            save_data(data)
            return {"message": "Usunięto pracownika"}
    raise HTTPException(status_code=404, detail="Nie znaleziono pracownika")
