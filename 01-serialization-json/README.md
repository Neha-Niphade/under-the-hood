# Book Management API

A beginner-friendly Django project demonstrating JSON serialization, deserialization, HTTP methods, and database operations through a simple Book Management API.

## Tech Stack

- **Language:** Python
- **Backend:** Django
- **Database:** SQLite
- **API Testing:** Thunder Client
- **Data Format:** JSON

## Features

- Create a book using POST.
- Retrieve all books using GET.
- Update a book using PUT.
- Delete a book using DELETE.
- Exchange data between client and server using JSON.
- Store book records persistently using SQLite.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/books/` | Retrieve all books |
| POST | `/books/add/` | Add a new book |
| PUT | `/books/update/{id}/` | Update a book |
| DELETE | `/books/delete/{id}/` | Delete a book |

## How to Run Locally

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd under-the-hood/01-serialization-json
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```powershell
   venv\Scripts\activate
   ```

4. Install Django:

   ```bash
   python -m pip install django
   ```

5. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

7. Test the endpoints using Thunder Client.

## Key Concepts Learned

- Client-server communication
- JSON serialization and deserialization
- HTTP request methods
- Django URL routing
- Django Models and ORM
- SQLite database operations
- CRUD operations

## Learning Objective

Understand how a backend API receives JSON data, processes requests, interacts with a database, and returns JSON responses.