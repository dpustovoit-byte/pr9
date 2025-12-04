from fastapi import FastAPI

app = FastAPI()

# === Завдання 2: Перша програма ===
@app.get("/")
def read_root():
    return {"message": "Вітаємо у FastAPI!"}


# === Завдання 3: Різні маршрути ===
@app.get("/about")
def about():
    return {"page": "Про нас", "description": "Інформація про сайт"}

@app.get("/contact")
def contact():
    return {"email": "example@example.com", "phone": "+380123456789"}

@app.get("/info")
def info():
    return {
        "name": "Іван Іваненко",
        "group": "КІТ-21",
        "interest": "Python, веб-розробка, ШІ"
    }


# === Завдання 4: Маршрути з параметрами ===
@app.get("/student/{student_id}")
def get_student(student_id: int):
    return {"student_id": student_id, "name": f"Студент №{student_id}", "group": "КІТ-21"}

@app.get("/greeting/{name}")
def greet_user(name: str):
    return {"message": f"Привіт, {name}!"}


# === Завдання 5: Параметри запиту ===
@app.get("/search")
def search_items(query: str, limit: int = 10):
    return {
        "query": query,
        "limit": limit,
        "results": f"Знайдено результати для '{query}' (максимум {limit})"
    }


# === Завдання 6: Комбінування типів параметрів ===
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None, show_details: bool = False):
    result = {"item_id": item_id}
    if q:
        result["query"] = q
    if show_details:
        result["details"] = "Детальна інформація про товар"
    return result


# === Завдання 7: Калькулятор ===
@app.get("/calc/add/{a}/{b}")
def add(a: float, b: float):
    return {"operation": "додавання", "result": a + b}

@app.get("/calc/subtract/{a}/{b}")
def subtract(a: float, b: float):
    return {"operation": "віднімання", "result": a - b}

@app.get("/calc/multiply/{a}/{b}")
def multiply(a: float, b: float):
    return {"operation": "множення", "result": a * b}

@app.get("/calc/divide/{a}/{b}")
def divide(a: float, b: float):
    if b == 0:
        return {"error": "Ділення на нуль неможливе"}
    return {"operation": "ділення", "result": a / b}

# Додаткове завдання: параметр запиту для вибору операції
@app.get("/calc")
def calc(a: float, b: float, operation: str = "add"):
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        result = a / b if b != 0 else "∞"
    else:
        return {"error": "Невідома операція"}
    return {"operation": operation, "result": result}


# === Завдання 8: API для студентів ===
students_db = {
    1: {"name": "Іван Петренко", "group": "КІТ-21", "grade": 90},
    2: {"name": "Марія Коваленко", "group": "КІТ-21", "grade": 85},
    3: {"name": "Петро Сидоренко", "group": "АВТ-22", "grade": 88},
    4: {"name": "Олег Шевченко", "group": "КІТ-21", "grade": 76},
}

@app.get("/students")
def get_all_students():
    return students_db

@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):
    if student_id in students_db:
        return students_db[student_id]
    return {"error": "Студента не знайдено"}

@app.get("/students/group/{group_name}")
def get_students_by_group(group_name: str):
    result = {sid: s for sid, s in students_db.items() if s["group"] == group_name}
    return result

# Додатковий маршрут: пошук студентів за оцінкою
@app.get("/students/grade/{min_grade}")
def get_students_by_grade(min_grade: int):
    result = {sid: s for sid, s in students_db.items() if s["grade"] >= min_grade}
    return result


# === Додаткові завдання ===
from datetime import datetime
import random

@app.get("/convert_temp")
def convert_temp(value: float, to: str = "F"):
    if to.upper() == "F":
        result = value * 9/5 + 32
    elif to.upper() == "C":
        result = (value - 32) * 5/9
    else:
        return {"error": "Невідомий тип конвертації"}
    return {"input": value, "to": to.upper(), "result": result}

@app.get("/time")
def current_time():
    return {"current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

@app.get("/random")
def random_number(start: int = 0, end: int = 100):
    return {"random_number": random.randint(start, end)}
