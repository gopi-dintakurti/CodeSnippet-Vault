# 🚀 CodeSnippet Vault

**A Code Snippet Management REST API built using Python, FastAPI, MySQL, and SQLAlchemy.**

CodeSnippet Vault is a backend application designed to help developers store, organize, search, and manage reusable programming code snippets.

The application allows developers to create categories and organize multiple code snippets under each category.

## 📌 Project Features

### 1. Category Management
- Create new categories.
- Retrieve all categories.
- Retrieve category details by ID.
- Update category information.
- Partially update category information.
- Delete categories along with their associated snippets.

### 2. Snippet Management
- Create new code snippets.
- Retrieve all stored snippets.
- Retrieve individual snippets by ID.
- Update existing snippets.
- Partially update snippets.
- Delete snippets.
- Assign snippets to categories using category names.

### 3. Search and Filtering
- Search snippets by title.
- Filter snippets by programming language.
- Filter snippets by category.

### 4. Database Relationships
- One-to-many relationship between Categories and Snippets.
- One category can contain multiple snippets.
- Each snippet belongs to a category.
- SQLAlchemy ORM handles database operations and relationships.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| MySQL | Relational database |
| SQLAlchemy | Object Relational Mapping |
| PyMySQL | MySQL database connectivity |
| Uvicorn | ASGI server |
| Swagger UI | API testing and documentation |

## 📂 Project Structure

```text
CodeSnippet-Vault/
│
├── main.py
├── models.py
├── database.py
├── dependencies.py
├── requirements.txt
├── README.md
│
└── docs/
    └── Project documentation
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/gopi-dintakurti/CodeSnippet-Vault.git
```

### Step 2: Navigate to the project folder

```bash
cd CodeSnippet-Vault
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install the dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Create the MySQL database

Open MySQL and execute:

```sql
CREATE DATABASE code_db;
```

Configure your own MySQL username, password, host, port, and database name in `database.py`.

**Important:** Never upload database passwords or other secret credentials to GitHub.

### Step 7: Run the application

```bash
uvicorn main:app --reload
```

## 🌐 API Documentation

Once the application is running, open the following URLs:

**Swagger UI:**

http://127.0.0.1:8000/docs

**ReDoc:**

http://127.0.0.1:8000/redoc

Use Swagger UI to explore and test the available API endpoints.

## 🔗 API Endpoints

### Category APIs

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/categories` | Create a category |
| GET | `/categories` | Retrieve all categories |
| GET | `/categories/{cat_id}` | Retrieve a category and its snippets |
| PUT | `/categories/{cat_id}` | Update a category |
| PATCH | `/categories/{cat_id}` | Partially update a category |
| DELETE | `/categories/{cat_id}` | Delete a category and its snippets |

### Snippet APIs

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/snippets` | Create a snippet |
| GET | `/snippets` | Retrieve all snippets |
| GET | `/snippets/{snpt_id}` | Retrieve a snippet by ID |
| PUT | `/snippets/{snpt_id}` | Update a snippet |
| PATCH | `/snippets/{snpt_id}` | Partially update a snippet |
| DELETE | `/snippets/{snpt_id}` | Delete a snippet |

### Search and Filter APIs

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/snippets/search?title=Python` | Search snippets by title |
| GET | `/snippets/language?language=Python` | Filter snippets by language |
| GET | `/snippets/category?category_name=Loops` | Filter snippets by category |

## 🗄️ Database Design

The project uses two main tables:

**Categories**
- id
- category_name
- description

**Snippets**
- id
- title
- code
- language
- description
- category_id
- created_at

The `category_id` field in the Snippets table references the Categories table.

## 📚 Concepts Practiced

Through this project, I gained practical experience in:

- Developing REST APIs using FastAPI.
- Implementing Create, Read, Update, and Delete operations.
- Connecting Python applications with MySQL.
- Using SQLAlchemy ORM.
- Implementing one-to-many relationships.
- Writing database queries using SQLAlchemy.
- Implementing search and filtering functionality.
- Handling errors using HTTPException.
- Testing APIs using Swagger UI.

## 🚀 Future Enhancements

- Implement sorting and pagination.
- Add Pydantic request validation.
- Develop a frontend using HTML, CSS, and JavaScript.
- Connect the frontend with backend APIs using Fetch API.

## 👨‍💻 Developer

**Gopi Dintakurti**

Aspiring Python Backend Developer

**Technologies:** Python | FastAPI | MySQL | SQLAlchemy | REST APIs

---

⭐ Thank you for visiting CodeSnippet Vault!

**GitHub Repository:**  
https://github.com/gopi-dintakurti/CodeSnippet-Vault
