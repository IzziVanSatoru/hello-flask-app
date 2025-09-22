# Hello Flask App 🚀

A simple **Flask-based REST API** project that demonstrates how to use **GET, POST, and DELETE** endpoints with an in-memory data store (list). This project is useful for learning the basics of Flask, testing APIs with Postman, and understanding CRUD operations.

---

## 📌 Purpose
- Learn how to structure a Flask project properly.
- Practice building RESTful APIs.
- Test API requests using **Postman** (GET, POST, DELETE).
- Simulate a database with a Python list (`data_store`).

---

## ⚙️ How it Works

### Workflow Diagram (Text-based)
```
        [Client / Postman]
                |
                v
        +----------------+
        |    Flask App   |
        +----------------+
        |   routes.py    |
        |----------------|
        | GET    → list all data
        | POST   → add new data
        | DELETE → remove data by username
        +----------------+
                |
                v
        [In-Memory data_store]
```

### Endpoints
- **GET /** → Returns all stored data.
- **POST /** → Accepts JSON body and stores it.
- **DELETE /** → Accepts JSON body with `username` and deletes matching entry.

---

## 🛠️ Installation

Clone this repository:
```bash
git clone https://github.com/your-username/hello-flask-app.git
cd hello-flask-app
```

Create a virtual environment (recommended):
```bash
python -m venv venv
```

Activate the environment:
- **Windows (PowerShell):**
  ```bash
  venv\Scripts\activate
  ```
- **Linux/Mac:**
  ```bash
  source venv/bin/activate
  ```

Install dependencies:
```bash
pip install flask
```

Run the app:
```bash
python run.py
```

App will be available at:
```
http://127.0.0.1:5000/
```

---

## 📬 Example Requests (Postman)

### GET
- Method: `GET`
- URL: `http://127.0.0.1:5000/`

### POST
- Method: `POST`
- URL: `http://127.0.0.1:5000/`
- Body (raw, JSON):
```json
{
  "username": "mastah",
  "message": "Hello Flask!"
}
```

### DELETE
- Method: `DELETE`
- URL: `http://127.0.0.1:5000/`
- Body (raw, JSON):
```json
{
  "username": "mastah"
}
```

---

## ✅ Notes
- This app does **not** use a real database (only an in-memory list). Restarting the server will clear all data.
- Designed for learning, testing, and experimenting with Flask + Postman.
