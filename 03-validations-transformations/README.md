# Chapter 3: Validations and Transformations

## Overview

This chapter focuses on how backend systems validate and transform incoming data before processing it.

Validation ensures that incoming data follows the expected rules, while transformation converts data into a consistent format that the application can work with.

These practices help maintain:

- Data integrity
- API security
- Consistent data formats
- Reliable business logic
- Meaningful error handling

## 1. Backend Architecture Overview

A typical backend application separates responsibilities into different layers.

### High-Level Design (HLD)

```mermaid
flowchart TD
    A[Client / Frontend] --> B[API Router]
    B --> C[Controller Layer]
    C --> D[Validation and Transformation]
    D --> E[Service Layer]
    E --> F[Repository Layer]
    F --> G[(Database)]

    G --> F
    F --> E
    E --> C
    C --> A
```

### Responsibilities of Each Layer

| Layer | Responsibility |
|---|---|
| Client | Sends HTTP requests and receives responses |
| API Router | Routes requests to the appropriate controller |
| Controller | Handles HTTP requests and responses |
| Validation | Checks and transforms incoming data |
| Service | Executes business logic |
| Repository | Handles database operations |
| Database | Stores application data |

### Separation of Concerns

Each layer should have a clearly defined responsibility.

- Controllers should not contain complex business logic.
- Services should handle business rules.
- Repositories should manage database operations.
- Validation should ensure that incoming data is safe and follows the expected structure.

This separation makes applications easier to maintain, test, and scale.

## 2. Where Do Validation and Transformation Fit?

Validation and transformation happen at the input boundary, before incoming data is used by business logic or database operations.

### Request Processing Flow

```mermaid
flowchart TD
    A[Incoming HTTP Request] --> B[Extract Request Data]
    B --> C[Validate Input]
    C --> D{Valid Data?}

    D -->|No| E[Return Validation Errors]
    D -->|Yes| F[Transform / Normalize Data]
    F --> G[Pass Validated Data to Business Logic]
    G --> H[Continue Processing]
```

Incoming data can come from different parts of an HTTP request:

- **Request Body:** JSON or form data sent through POST, PUT or PATCH.
- **Query Parameters:** Values passed in the URL after `?`.
- **Path Parameters:** Dynamic values included in the URL path.
- **Headers:** Metadata such as content type and authorization information.

All relevant inputs should be validated before they are trusted or processed.

## 3. Types of Validation

### 3.1 Syntactic Validation

Checks whether the input follows the expected format or structure.

Examples:

- Valid email format.
- Correct date format.
- Username contains only permitted characters.
- Required fields are present.

### 3.2 Semantic Validation

Checks whether the input makes logical sense according to application rules.

Examples:

- Age must be at least 18.
- Date of birth cannot be in the future.
- Password and confirm-password fields must match.
- A pagination page number cannot be zero or negative.

### 3.3 Type Validation

Checks whether the received value has the expected data type.

Examples:

- Age must be an integer.
- Email must be a string in a valid email format.
- Skills must be provided as a list.
- Every skill in the list must be a string.

## 4. Validation vs Transformation

| Validation | Transformation |
|---|---|
| Checks whether input is acceptable | Converts input into a consistent format |
| Rejects invalid data | Normalizes or converts valid data |
| Example: checking email format | Example: converting email to lowercase |
| Example: checking age range | Example: converting query string `"2"` to integer `2` |

### Examples of Transformation

- Converting email addresses to lowercase.
- Removing unnecessary whitespace.
- Converting pagination query parameters from strings to integers.
- Normalizing phone number formats.
- Converting date strings into date objects.

Validation and transformation work together to ensure that business logic receives clean and predictable data.

## 5. Why Backend Validation Is Necessary

Frontend validation improves the user experience by catching mistakes before a request is sent.

However, frontend validation alone is not sufficient.

A user can bypass frontend checks and send requests directly through tools such as Postman, Thunder Client, or custom scripts.

Therefore:

- Frontend validation improves user experience.
- Backend validation protects data integrity and application security.
- Database constraints provide an additional layer of protection.

**Important:** Never trust incoming client data, even if it has already been validated on the frontend.

## 6. Validation in Django REST Framework

Django REST Framework provides serializers to validate and transform incoming data.

A serializer defines the expected structure and rules for incoming data.

### Important Serializer Methods and Attributes

| Method / Attribute | Purpose |
|---|---|
| `serializer.is_valid()` | Runs validation |
| `serializer.validated_data` | Returns validated and transformed data |
| `serializer.errors` | Returns validation errors |
| `validate_fieldname()` | Performs field-level custom validation |
| `validate()` | Performs object-level or cross-field validation |
| `serializer.save()` | Creates or updates an object when configured with the appropriate methods |

### Field-Level Validation

Used when a validation rule applies to an individual field.

Example:

```python
def validate_username(self, value):
    if " " in value:
        raise serializers.ValidationError(
            "Username cannot contain spaces."
        )
    return value
```

### Object-Level Validation

Used when validation depends on multiple fields.

Example:

```python
def validate(self, data):
    if data["password"] != data["confirm_password"]:
        raise serializers.ValidationError(
            {"confirm_password": "Passwords do not match."}
        )
    return data
```

## 7. Practical Implementation

This chapter implements three serializers using Django REST Framework.

### 7.1 RegistrationSerializer

Validates registration-related data.

**Validation rules:**

| Field | Validation |
|---|---|
| Username | Minimum 3 and maximum 30 characters |
| Username | Cannot contain spaces |
| Email | Must follow valid email format |
| Email | Normalized to lowercase |
| Age | Must be between 18 and 120 |
| Password | Minimum 8 characters |
| Confirm Password | Must match password |
| Date of Birth | Cannot be a future date |

**Key concepts used:**

- `CharField`
- `EmailField`
- `IntegerField`
- `DateField`
- `min_length`
- `max_length`
- `min_value`
- `max_value`
- `write_only`
- `validate_username()`
- `validate_email()`
- `validate_date_of_birth()`
- `validate()`

### 7.2 PaginationSerializer

Validates pagination query parameters.

| Field | Validation |
|---|---|
| Page | Minimum value: 1 |
| Limit | Minimum value: 1 |
| Limit | Maximum value: 100 |

Example request:

```http
GET /api/items/?page=2&limit=20
```

Query parameters arrive as strings, but DRF's `IntegerField` converts valid values into integers during validation.

Example validated data:

```json
{
    "page": 2,
    "limit": 20
}
```

### 7.3 SkillsSerializer

Validates a list of skills.

**Validation rules:**

- Skills must be provided as a list.
- The list cannot be empty.
- Every item must be a string.
- Numbers and other non-string values are rejected.

**Key concepts used:**

- `ListField`
- `JSONField`
- `validate_skills()`
- Custom type validation

A strict type check is important because DRF's `CharField` can coerce certain non-string values, such as integers, into strings.

Using `JSONField` preserves the original JSON value types, allowing custom validation to reject invalid types.

## 8. Actual Implementation Architecture

The practical implementation uses Django REST Framework's APIView and serializers.

```mermaid
flowchart TD
    A[Thunder Client] --> B[Django URL Router]
    B --> C[APIView]
    C --> D[DRF Serializer]
    D --> E{is_valid?}

    E -->|Yes| F[validated_data]
    E -->|No| G[serializer.errors]

    F --> H[HTTP 200 Response]
    G --> I[HTTP 400 Response]

    H --> A
    I --> A
```

### Implementation Flow

1. Thunder Client sends an HTTP request.
2. Django URL routing directs the request to the appropriate APIView.
3. The view passes request data or query parameters to a serializer.
4. The serializer validates the incoming data.
5. If valid, the application receives `validated_data`.
6. If invalid, the serializer provides structured errors.
7. The view returns the appropriate HTTP response.

**Note:** The current project focuses on validation and transformation. Separate service and repository layers, database persistence, and authentication middleware are not implemented in this chapter.

## 9. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/register/` | Validate registration data |
| GET | `/api/items/` | Validate pagination parameters |
| POST | `/api/skills/` | Validate a list of skills |

Base URL:

```text
http://127.0.0.1:8000
```

## 10. Testing with Thunder Client

All endpoints were tested using Thunder Client.

### Registration API

**Endpoint:** `POST /api/register/`

Test cases:

- Valid registration data.
- Username containing spaces.
- Invalid email format.
- Age below the minimum limit.
- Password shorter than 8 characters.
- Password and confirm-password mismatch.
- Future date of birth.

### Pagination API

**Endpoint:** `GET /api/items/`

Test cases:

| Input | Expected Result |
|---|---|
| `?page=2&limit=20` | 200 OK |
| `?page=0&limit=20` | 400 Bad Request |
| `?page=2&limit=150` | 400 Bad Request |
| `?page=abc&limit=20` | 400 Bad Request |

### Skills API

**Endpoint:** `POST /api/skills/`

Valid request:

```json
{
    "skills": ["Python", "Django", "SQL"]
}
```

Expected: `200 OK`

Invalid request:

```json
{
    "skills": ["Python", 123, "SQL"]
}
```

Expected: `400 Bad Request`

Another invalid request:

```json
{
    "skills": []
}
```

Expected: `400 Bad Request`

## 11. HTTP Status Codes Used

| Status Code | Meaning | When Used |
|---|---|---|
| 200 OK | Request successful | Valid input |
| 400 Bad Request | Invalid client input | Serializer validation failure |

The registration endpoint currently validates the data but does not create a user in the database. Therefore, its success response indicates successful validation, not successful account creation.

## 12. Important Takeaways

- Validation should happen at the backend input boundary.
- Never rely only on frontend validation.
- Syntactic validation checks format.
- Semantic validation checks logical correctness.
- Type validation checks expected data types.
- Field-level validation handles individual fields.
- Object-level validation handles relationships between fields.
- Transformation normalizes data before processing.
- DRF serializers provide built-in and custom validation mechanisms.
- `validated_data` contains data after successful validation.
- `errors` contains details about invalid input.
- Database constraints provide an additional layer of protection.
- Clear separation of concerns makes backend applications easier to maintain.

## 13. Tools & Technologies

- Python
- Django
- Django REST Framework
- Thunder Client
- Visual Studio Code
- Git and GitHub

## 14. Learning Outcome

By completing this chapter, I learned how to:

- Understand the role of validation and transformation in backend architecture.
- Differentiate syntactic, semantic, and type validation.
- Validate request body and query parameters using DRF serializers.
- Implement field-level and object-level custom validation.
- Normalize incoming data.
- Handle invalid input using appropriate HTTP status codes.
- Test API validation scenarios using Thunder Client.

## Important Concepts to Remember

| Concept |Meaning|
|---|---|
| **Validation** | Checking whether incoming data follows defined rules. |
| **Transformation** | Converting valid input into a consistent, usable format. |
| **Input Boundary** | Validate data before passing it to business logic. |
| **Syntactic Validation** | Checks format. Example: valid email format. |
| **Semantic Validation** | Checks logical correctness. Example: age must be 18 or above. |
| **Type Validation** | Checks data types. Example: age must be an integer. |
| **Field-Level Validation** | Validates one field using `validate_fieldname()`. |
| **Object-Level Validation** | Validates relationships between fields using `validate()`. |
| **Data Integrity** | Ensures stored and processed data remains correct and consistent. |
| **Backend Validation** | Mandatory because frontend validation can be bypassed. |