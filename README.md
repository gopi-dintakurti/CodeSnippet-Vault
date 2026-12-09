# CodeSnippet Vault – Code Snippet Management API

CodeSnippet Vault is a REST API project developed using **Python, FastAPI, MySQL, and SQLAlchemy ORM**. It provides a structured way to organize, store, retrieve, search, filter, and manage reusable programming code snippets using categories.

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy ORM
- REST API
- Swagger UI

## Features

### Category Management
- Create new categories.
- Retrieve all categories.
- Retrieve a single category with related snippets.
- Update category details.
- Partially update category details.
- Delete categories along with their associated snippets.

### Snippet Management
- Create and store code snippets.
- Retrieve all snippets.
- Retrieve a single snippet.
- Update snippet details.
- Partially update snippet details.
- Delete snippets.

### Search and Filtering
- Search snippets by title.
- Filter snippets by programming language.
- Filter snippets by category.

## Database Design

This project uses two related database tables.

**Categories Table**

| Column | Description |
|---|---|
| id | Primary key |
| category_name | Category name |
| description | Category description |

**Snippets Table**

| Column | Description |
|---|---|
| id | Primary key |
| title | Snippet title |
| code | Source code |
| language | Programming language |
| description | Snippet description |
| category_id | Foreign key |
| created_at | Creation timestamp |

**Database Relationship: One-to-Many**

One category can contain multiple snippets, while each snippet belongs to one category.

## Project Structure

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
└── screenshots/
    ├── api-overview.png
    ├── create-snippet.png
    ├── all-snippets.png
    └── search-filtering.png
```

## Installation and Setup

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

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

- Create a MySQL database.
- Configure your database connection in the application.
- Make sure your database credentials are kept private.

### 7. Run the application

```bash
uvicorn main:app --reload
```

### 8. Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Category Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/categories` | Create category |
| GET | `/categories` | Retrieve all categories |
| GET | `/categories/{cat_id}` | Retrieve category details |
| PUT | `/categories/{cat_id}` | Update category |
| PATCH | `/categories/{cat_id}` | Partially update category |
| DELETE | `/categories/{cat_id}` | Delete category |

### Snippet Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/snippets` | Create snippet |
| GET | `/snippets` | Retrieve all snippets |
| GET | `/snippets/{snpt_id}` | Retrieve a single snippet |
| PUT | `/snippets/{snpt_id}` | Update snippet |
| PATCH | `/snippets/{snpt_id}` | Partially update snippet |
| DELETE | `/snippets/{snpt_id}` | Delete snippet |
| GET | `/snippets/search` | Search snippets by title |
| GET | `/snippets/language` | Filter by programming language |
| GET | `/snippets/category` | Filter by category |

## Project Screenshots

### API Overview
![API Overview](https://raw.githubusercontent.com/gopi-dintakurti/CodeSnippet-Vault/main/screenshots/api-overview.png)

### Create Snippet
![Create Snippet](https://raw.githubusercontent.com/gopi-dintakurti/CodeSnippet-Vault/main/screenshots/create-snippet.png)

### Retrieve All Snippets
![All Snippets](https://raw.githubusercontent.com/gopi-dintakurti/CodeSnippet-Vault/main/screenshots/all-snippets.png)

### Search and Filtering
![Search and Filtering](https://raw.githubusercontent.com/gopi-dintakurti/CodeSnippet-Vault/main/screenshots/search-filtering.png)

## Learning Outcomes

- Developed REST APIs using FastAPI.
- Implemented CRUD operations using SQLAlchemy ORM.
- Integrated MySQL with a Python application.
- Implemented one-to-many database relationships.
- Practiced database queries for searching and filtering.
- Handled HTTP exceptions and API responses.
- Tested API endpoints using Swagger UI.

## Author

**Gopi Dintakurti**

- GitHub: https://github.com/gopi-dintakurti
- LinkedIn: https://www.linkedin.com/in/gopi-dintakurti-51a67433a/
