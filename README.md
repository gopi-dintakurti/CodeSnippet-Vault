# CodeSnippet Vault – Code Snippet Management API

CodeSnippet Vault is a REST API project developed using **Python, FastAPI, MySQL, and SQLAlchemy ORM**. It helps developers organize, store, retrieve, search, filter, and manage reusable programming code snippets using categories.

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy ORM
- REST API
- Swagger UI

## Features

### 1. Category Management
- Create new categories.
- Retrieve all categories.
- Retrieve a single category with related snippets.
- Update category details.
- Partially update category details.
- Delete categories along with their associated snippets.

### 2. Snippet Management
- Create and store code snippets.
- Retrieve all snippets.
- Retrieve a single snippet.
- Update snippet details.
- Partially update snippet details.
- Delete snippets.

### 3. Search and Filtering
- Search snippets by title.
- Filter snippets by programming language.
- Filter snippets by category.

## Database Design

This project uses two related database tables.

### Categories Table

| Column | Description |
|---|---|
| id | Primary Key |
| category_name | Category name |
| description | Category description |

### Snippets Table

| Column | Description |
|---|---|
| id | Primary Key |
| title | Snippet title |
| code | Source code |
| language | Programming language |
| description | Snippet description |
| category_id | Foreign Key |
| created_at | Creation timestamp |

### Database Relationship

**One-to-Many Relationship**

- One category can contain multiple snippets.
- Each snippet belongs to one category.
- The `category_id` in the Snippets table references the `id` in the Categories table.

## Project Structure

```text
CodeSnippetVault/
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
    ├── search-filtering.png
    └── update-delete-snippet.png
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gopi-dintakurti/CodeSnippet-Vault.git
```

### 2. Navigate to the Project Directory

```bash
cd CodeSnippet-Vault
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

- Create a MySQL database.
- Configure the database connection in the application.
- Keep your database credentials private.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

### 8. Access API Documentation

Open the following URL in your browser:

`http://127.0.0.1:8000/docs`

Swagger UI allows you to explore and test the available API endpoints.

## API Endpoints

### Category Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/categories` | Create a category |
| GET | `/categories` | Retrieve all categories |
| GET | `/categories/{cat_id}` | Retrieve category details |
| PUT | `/categories/{cat_id}` | Update category details |
| PATCH | `/categories/{cat_id}` | Partially update category |
| DELETE | `/categories/{cat_id}` | Delete a category |

### Snippet Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/snippets` | Create a snippet |
| GET | `/snippets` | Retrieve all snippets |
| GET | `/snippets/{snpt_id}` | Retrieve a single snippet |
| PUT | `/snippets/{snpt_id}` | Update snippet details |
| PATCH | `/snippets/{snpt_id}` | Partially update snippet |
| DELETE | `/snippets/{snpt_id}` | Delete a snippet |
| GET | `/snippets/search` | Search snippets by title |
| GET | `/snippets/language` | Filter snippets by language |
| GET | `/snippets/category` | Filter snippets by category |

## Project Screenshots

The `screenshots` folder contains five screenshots demonstrating the API functionality.

1. API Overview
2. Create Snippet
3. Retrieve All Snippets
4. Search and Filtering
5. Update and Delete Snippet

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing REST APIs using FastAPI.
- Implementing CRUD operations using SQLAlchemy ORM.
- Connecting Python applications with MySQL.
- Implementing one-to-many database relationships.
- Writing database queries for searching and filtering.
- Handling HTTP exceptions and API responses.
- Testing API endpoints using Swagger UI.

## Author

**Gopi Dintakurti**

- GitHub: https://github.com/gopi-dintakurti
- LinkedIn: https://www.linkedin.com/in/gopi-dintakurti-51a67433a/
