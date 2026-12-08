# 🚀 CodeSnippet Vault

A REST API built with **Python, FastAPI, MySQL, and SQLAlchemy** to organize, store, search, and manage reusable programming code snippets.

## 📌 Project Overview

CodeSnippet Vault is a backend application that helps developers maintain their frequently used code snippets in an organized way.

Users can create categories and store multiple code snippets under each category. The API provides CRUD operations, search functionality, and filtering options to manage snippets efficiently.

## ✨ Features

### 📂 Category Management
- Create new categories.
- Retrieve all categories.
- Retrieve a category by ID.
- Update category details.
- Partially update category details.
- Delete a category along with its associated snippets.

### 💻 Snippet Management
- Create new code snippets.
- Retrieve all snippets.
- Retrieve a snippet by ID.
- Update snippet details.
- Partially update snippet details.
- Delete snippets.

### 🔍 Search & Filtering
- Search snippets by title.
- Filter snippets by programming language.
- Filter snippets by category.

### 🗄️ Database Relationship
- One-to-many relationship between Categories and Snippets.
- Each category can contain multiple snippets.
- Each snippet belongs to one category.
- SQLAlchemy ORM is used for database operations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| MySQL | Database management |
| SQLAlchemy | ORM and database operations |
| Uvicorn | ASGI server |
| Swagger UI | API documentation and testing |

## 📁 Project Structure

```text
CodeSnippet-Vault/
│
├── main.py
├── models.py
├── database.py
├── dependencies.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/gopi-dintakurti/CodeSnippet-Vault.git
```

### 2. Navigate to the project directory

```bash
cd CodeSnippet-Vault
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL Database

- Create a MySQL database for the project.
- Configure your database connection in `database.py`.
- Use your own database credentials.
- Do not upload passwords or sensitive credentials to GitHub.

### 7. Run the application

```bash
uvicorn main:app --reload
```

## 🌐 API Documentation

After starting the application, open:

**Swagger UI:**
```text
http://127.0.0.1:8000/docs
```

**ReDoc:**
```text
http://127.0.0.1:8000/redoc
```

You can test all available API endpoints directly through Swagger UI.

## 🔗 Main API Endpoints

### Category APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/categories` | Create a category |
| GET | `/categories` | Get all categories |
| GET | `/categories/{cat_id}` | Get category details |
| PUT | `/categories/{cat_id}` | Update a category |
| PATCH | `/categories/{cat_id}` | Partially update a category |
| DELETE | `/categories/{cat_id}` | Delete a category |

### Snippet APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/snippets` | Create a snippet |
| GET | `/snippets` | Get all snippets |
| GET | `/snippets/{snpt_id}` | Get a snippet by ID |
| PUT | `/snippets/{snpt_id}` | Update a snippet |
| PATCH | `/snippets/{snpt_id}` | Partially update a snippet |
| DELETE | `/snippets/{snpt_id}` | Delete a snippet |

### Search & Filter APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/snippets/search?title=Python` | Search by title |
| GET | `/snippets/language?language=Python` | Filter by language |
| GET | `/snippets/category?category_name=Loops` | Filter by category |

## 🧠 What I Learned

While developing this project, I gained practical experience in:

- Building REST APIs using FastAPI.
- Implementing CRUD operations.
- Connecting FastAPI with MySQL.
- Working with SQLAlchemy ORM.
- Establishing one-to-many database relationships.
- Implementing search and filtering using SQLAlchemy queries.
- Handling API errors using HTTPException.
- Testing APIs using Swagger UI.

## 🚀 Future Improvements

- Add pagination and sorting.
- Implement input validation using Pydantic.
- Develop a frontend using HTML, CSS, and JavaScript.
- Integrate frontend and backend using Fetch API.

## 👨‍💻 Developer

**Gopi Dintakurti**

Aspiring Python Backend Developer

**Skills:** Python | FastAPI | MySQL | SQLAlchemy | REST APIs

---

⭐ If you find this project useful, feel free to explore the repository!
