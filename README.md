# ⚽ FastAPI Football Manager API

🚀 A simple yet powerful REST API built using **FastAPI** to manage football players with full CRUD operations and validation.

---

## 🔥 Features

✅ Add new players
✅ View all players
✅ Update player details
✅ Delete players
✅ Unique validation:

* No duplicate jersey numbers
* No duplicate player names

✅ Built with clean architecture:

* `models.py` → Database models
* `schemas.py` → Request/Response validation
* `crud.py` → Business logic
* `database.py` → DB connection
* `main.py` → API routes

---

## 🛠️ Tech Stack

* ⚡ FastAPI (Backend framework)
* 🐍 Python
* 🗄️ SQLite (Database)
* 📦 Pydantic (Validation)

---

## 📁 Project Structure

```
.
├── main.py
├── crud.py
├── models.py
├── schemas.py
├── database.py
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/your-repo.git](https://github.com/jibin-joy/Python-fastapi-football-manager
cd your-repo
```

---

### 2️⃣ Create virtual environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```
pip install fastapi uvicorn
```

---

### 4️⃣ Run the server

```
uvicorn main:app --reload
```

---

## 🌐 API Endpoints

| Method | Endpoint      | Description     |
| ------ | ------------- | --------------- |
| POST   | /players      | Add new player  |
| GET    | /players      | Get all players |
| PUT    | /players/{id} | Update player   |
| DELETE | /players/{id} | Delete player   |

---

## 📌 Example Request

### ➕ Add Player

```
POST /players
```

```json
{
  "name": "Messi",
  "position": "Forward",
  "number": 10
}
```

---

## 🧠 Validation Rules

* Player name must be unique
* Jersey number must be unique
* Number must be an integer

---

## 📷 API Docs (Swagger UI)

Once the server is running:

👉 http://127.0.0.1:8000/docs

Interactive API documentation powered by Swagger 🚀

---

## 💡 Future Improvements

* 🔐 Authentication (JWT)
* 📄 Pagination & search
* 🐳 Docker support
* 🌍 Deployment (AWS / Render)

---

## 🤝 Contributing

Feel free to fork this repo and improve it!

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---

## 👨‍💻 Author

Developed by **Jibin Joy**
