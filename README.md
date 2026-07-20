# 📝 Notes App – Full-Stack Notes Management System

A modern full-stack Notes Management application built with **FastAPI**, **SQLAlchemy**, and **JavaScript**, featuring secure JWT authentication, note management, tags, search, file uploads, and pagination.

This project was built to strengthen my backend development skills by implementing real-world application architecture, database relationships, REST APIs, and frontend-backend integration.


# ✨ Features

### 🔐 Authentication

* User Registration
* User Login
* JWT Authentication
* Protected API Routes

### 📝 Notes Management

* Create Notes
* View Notes
* Update Notes
* Delete Notes

### 🏷️ Tags

* Add Tags to Notes
* Many-to-Many Relationship
* Filter Notes by Tags

### 🔍 Search

* Search notes by title
* Search notes by content

### 📎 File Upload

* Upload attachments
* Store uploaded file paths
* View uploaded files

### 📄 Pagination

* Efficient loading of notes
* Page & Limit based API

### 🏗 Clean Architecture

* Modular project structure
* Separation of routes, services, models and database
* RESTful API design


# 🛠 Tech Stack

### Backend

* FastAPI
* SQLAlchemy
* SQLite
* JWT Authentication
* Pydantic

### Frontend

* HTML5
* CSS3
* JavaScript
* Tailwind CSS

### Tools

* Git
* GitHub
* VS Code

---

# 📂 Project Structure

```text
Notes-App/
│
├── app/
│   ├── controllers/
│   ├── database/
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── main.py
│   └── ...
│
├── frontend/
│   ├── css/
│   ├── js/
│   ├── index.html
│   └── dashboard.html
│
├── uploads/
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🗄 Database Design

### One-to-Many

```text
User
 └── Notes
```

One user can own multiple notes.

---

### Many-to-Many

```text
Notes
   ↕
 note_tags
   ↕
Tags
```

A note can have multiple tags, and a tag can belong to multiple notes.

---

# 🚀 Getting Started

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Backend

```bash
uvicorn app.main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI automatically generates interactive API documentation.

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Run the Frontend

Open the `frontend` folder using **VS Code Live Server** or any static server.

---

# 📡 API Endpoints

## Authentication

| Method | Endpoint         | Description   |
| ------ | ---------------- | ------------- |
| POST   | `/auth/register` | Register User |
| POST   | `/auth/login`    | Login User    |

---

## Notes

| Method | Endpoint      | Description |
| ------ | ------------- | ----------- |
| GET    | `/notes`      | Get Notes   |
| POST   | `/notes`      | Create Note |
| PUT    | `/notes/{id}` | Update Note |
| DELETE | `/notes/{id}` | Delete Note |

---

## Tags

| Method | Endpoint |
| ------ | -------- |
| GET    | `/tags`  |
| POST   | `/tags`  |

---

## Search

```http
GET /notes?search=python
```

---

## Pagination

```http
GET /notes?page=1&limit=10
```

---

## File Upload

```http
POST /notes/{id}/upload
```

---

# 🧠 What I Learned

During this project I gained practical experience with:

* Designing scalable database relationships
* One-to-Many and Many-to-Many modeling
* Building secure JWT authentication
* REST API development with FastAPI
* SQLAlchemy ORM
* Pagination and search implementation
* File upload handling
* Frontend and backend integration
* CORS configuration
* Project organization using Clean Architecture
* Debugging API and frontend integration issues

---

# 🔮 Future Improvements

* Password reset functionality
* Rich text editor
* Dark mode
* Cloud file storage (Cloudinary / AWS S3)
* Docker support
* PostgreSQL support
* Unit & integration testing
* Responsive mobile UI
* User profile management

---

# 🤝 Contributing

Contributions, issues, and suggestions are welcome.

Feel free to fork the repository and create a pull request.

---

If you found this project useful, consider giving it a ⭐ on GitHub.
