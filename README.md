# 🎓 Student Management API

A simple RESTful API built with **FastAPI** that demonstrates the fundamentals of backend development, including creating API endpoints, handling requests, validating data with **Pydantic**, and performing CRUD operations using an in-memory data store.

> **Note:** This project was built as part of my backend development learning journey and is included in my GitHub portfolio.

---

## 🚀 Features

* Add a new student
* View all students
* Retrieve a student by index
* Delete a student by index
* Automatic request validation using Pydantic
* Interactive API documentation with Swagger UI

---

## 🛠️ Tech Stack

* Python
* FastAPI
* Pydantic
* Uvicorn

---

## 📂 Project Structure

```text
.
├── main.py
└── README.md
```

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/your-repository.git
```

2. Navigate to the project folder:

```bash
cd your-repository
```

3. Install dependencies:

```bash
pip install fastapi uvicorn
```

---

## ▶️ Run the Application

Start the development server:

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

## 📖 API Documentation

FastAPI automatically generates interactive documentation.

* Swagger UI:

  ```
  http://127.0.0.1:8000/docs
  ```

* ReDoc:

  ```
  http://127.0.0.1:8000/redoc
  ```

---

## 📌 API Endpoints

| Method | Endpoint            | Description               |
| ------ | ------------------- | ------------------------- |
| POST   | `/students`         | Add a new student         |
| GET    | `/students`         | Get all students          |
| GET    | `/students/{index}` | Get a student by index    |
| DELETE | `/students/{index}` | Delete a student by index |

---

## 📝 Example Request

**POST** `/students`

```json
{
  "name": "John",
  "age": 20
}
```

### Response

```json
{
  "message": "Student added"
}
```

---

## ⚠️ Limitations

* Data is stored only in memory.
* All data is lost when the server stops.
* No database integration.
* No update (`PUT`/`PATCH`) endpoint.
* No error handling for invalid indexes.

---

## 📚 Learning Outcomes

Through this project, I practiced:

* Building REST APIs with FastAPI
* Defining request models using Pydantic
* Handling HTTP methods (GET, POST, DELETE)
* Working with path parameters
* Running FastAPI applications with Uvicorn
* Testing APIs using Swagger UI

---

## 📄 License

This project is open-source and available for learning and educational purposes.
