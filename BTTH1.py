from fastapi import FastAPI

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2020,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Web Development",
        "author": "Tran Thi B",
        "category": "web",
        "year": 2021,
        "is_available": False,
    },
    {
        "id": 3,
        "title": "Database Design",
        "author": "Le Van C",
        "category": "database",
        "year": 2019,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Network Basics",
        "author": "Pham Thi D",
        "category": "network",
        "year": 2018,
        "is_available": True,
    },
    {
        "id": 5,
        "title": "Advanced Python",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2024,
        "is_available": False,
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True,
    },
]

app = FastAPI()


@app.get("/health")
def get_check():
    return {"message": "Library API is running"}


@app.get("/books")
def get_all_book():
    return books
