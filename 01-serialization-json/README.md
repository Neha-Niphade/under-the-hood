# Book Management API

A beginner-friendly Django project demonstrating JSON serialization, deserialization, HTTP methods, and database operations through a simple Book Management API.
## Central Prob:
A client and a server need a common format to exchange data, even if they use different programming languages.

For example, imagine a frontend built with JavaScript communicating with your Django backend built with Python.
- JavaScript has its own objects.
- Python has its own dictionaries.
- They need a common format to exchange information.
- JSON acts as that common format.

The two concepts:
Serialization
Python → JSON
(Converts Python data into JSON so it can be transmitted.)
json.dumps(data)
- Serialization: JsonResponse() converts Python data into a JSON response.


Deserialization
JSON → Python
(Converts incoming JSON into Python data.)
json.loads(data)
Deserialization: json.loads(request.body) converts incoming JSON into Python data.
## Tech Stack

- **Language:** Python
- **Backend:** Django
- **Database:** SQLite
- **API Testing:** Thunder Client
- **Data Format:** JSON

## Architecture

The following diagram illustrates how the client communicates with the Django backend, how JSON data is serialized and deserialized, and how the backend interacts with the SQLite database

```mermaid
flowchart TD
    A["Client<br/>(Thunder Client)"] -->|"HTTP Request + JSON"| B["Django URL Routing"]
    B --> C["Django Views"]
    C --> D{"HTTP Method"}

    D -->|"POST / PUT"| E["JSON Deserialization<br/>json.loads()"]
    D -->|"GET"| F["Fetch Book Records"]
    D -->|"DELETE"| G["Find Book by ID"]

    E --> H["Django ORM"]
    F --> H
    G --> H

    H <-->|"CRUD Operations"| I[("SQLite Database")]

    H --> J["Python Data"]
    J --> K["JSON Serialization<br/>JsonResponse()"]
    K -->|"HTTP Response + JSON"| A
```

## Data Flow

The client sends an HTTP request to the Django backend.

Django URL routing directs the request to the appropriate view.

The view processes the request based on its HTTP method.

Incoming JSON is deserialized into Python data where required.

Django ORM performs database operations using SQLite.

The backend returns the result as a JSON response. 
## Note

`@csrf_exempt` is used on write operations for local API testing with Thunder Client. This is a learning project; production applications should implement appropriate CSRF protection and request validation.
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
   python -m pip install -r requirements.txt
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

I built a Book Management API using Django to understand the fundamentals of serialization and deserialization.

The API allows clients to perform CRUD operations on book records using HTTP methods like GET, POST, PUT and DELETE.

When a client sends JSON data through a POST or PUT request, I use Python's `json.loads()` to deserialize the incoming request body into a Python dictionary.

I then use Django ORM to perform database operations with SQLite.

For responses, I use Django's `JsonResponse()` to serialize Python data into JSON and send it back to the client.

Through this project, I understood how data flows between a client, backend, and database, along with how JSON enables communication between different systems.

---
Q1. What is serialization?

Serialization is the process of converting a data structure or object into a format such as JSON so that it can be transmitted or stored.

Q2. What is deserialization?

Deserialization is the reverse process of converting serialized data, such as JSON, back into a usable data structure or object.

Q3. Why do we need serialization?

Because different systems may use different programming languages and data structures. Serialization provides a common format for exchanging data.

Q4. What is the difference between json.dumps() and json.loads()?
Function	Operation
json.dumps()	Python → JSON string
json.loads()	JSON string → Python object

Also remember:
- dump() writes JSON to a file.
- load() reads JSON from a file.
Q5. Is JSON the same as a Python dictionary?

No. JSON is a data-interchange format, whereas a Python dictionary is a Python data structure. They may look similar, but they are not the same thing.

Q6. Does Django's JsonResponse() perform serialization?

Yes. It takes Python data (typically a dictionary) and serializes it into a JSON HTTP response.
