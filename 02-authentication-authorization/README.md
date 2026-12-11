# Authentication and Authorization

A hands-on backend engineering project exploring authentication, authorization, identity management, and API security using Django and Django REST Framework.

The project combines backend implementation with the study of security concepts used in real-world applications. It focuses on understanding how authentication works internally, implementing secure API endpoints, and learning the trade-offs between different authentication mechanisms.

## 1. Project Objectives

The primary objectives are:

- Understand the difference between authentication and authorization.
- Implement user registration and login APIs.
- Understand secure password storage and password validation.
- Implement session-based authentication.
- Understand how cookies and server-side sessions work.
- Protect APIs using authentication and permissions.
- Understand JWT, API keys, OAuth 2.0, OpenID Connect, and SSO.
- Explore role-based and object-level authorization.
- Understand common authentication attacks and their prevention.

## 2. Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend framework |
| Django REST Framework | REST API development |
| SQLite | Development database |
| Django Authentication System | User management and authentication |
| Thunder Client | API testing |
| Git and GitHub | Version control |

## 3. Authentication vs Authorization

These are two different security concepts.

### Authentication

Authentication answers:

**Who are you?**

It verifies the identity of a user.

Examples:
- Username and password.
- One-time passwords (OTP).
- Biometric verification.
- Multi-factor authentication (MFA).

### Authorization

Authorization answers:

**What are you allowed to do?**

It determines what an authenticated user can access or perform.

Examples:
- An admin can manage users.
- A normal user can access their own profile.
- A user cannot modify another user's private information.

Authentication establishes identity; authorization determines access.

## 4. Core Security Concepts

### 4.1 Password Hashing and Salting

Passwords should never be stored as plain text.

**Hashing** converts a password into a derived value using a one-way password hashing algorithm.

Unlike encryption, hashing is not designed to be reversed to retrieve the original password.

**Salting** adds a unique random value to each password before hashing. This makes precomputed hash attacks, such as rainbow-table attacks, less effective.

Django provides built-in password hashing and verification mechanisms.

In this project, user creation uses Django's `create_user()` method rather than directly saving a plain-text password.

Important methods:

- `create_user()` – creates a user and hashes the supplied password.
- `set_password()` – securely sets a user's password.
- `check_password()` – verifies a supplied password against the stored hash.

### 4.2 Serialization and Deserialization

Serialization converts complex Python objects into formats such as JSON.

Deserialization converts incoming data into Python-compatible data structures.

In Django REST Framework, serializers also perform validation.

This project uses serializers to:
- Validate registration data.
- Validate login credentials' input format.
- Prevent password fields from appearing in serialized output using `write_only=True`.

### 4.3 Sessions and Cookies

HTTP is stateless. By default, the server does not automatically remember previous requests.

Sessions allow the application to maintain user authentication across multiple requests.

**Session authentication flow:**

1. The user submits login credentials.
2. Django verifies the credentials using `authenticate()`.
3. If valid, Django's `login()` function establishes an authenticated session.
4. Django creates a server-side session.
5. The client receives a session identifier through a cookie named `sessionid`.
6. The client sends the cookie with subsequent requests.
7. Django identifies the corresponding session and makes the authenticated user available through `request.user`.

Important distinction:

| Component | Purpose |
|---|---|
| `sessionid` | Identifies a session |
| `django_session` | Database table storing session data |
| `request.user` | Represents the currently authenticated user |

The session ID is not the user's password. It should nevertheless be treated as a sensitive credential.

### 4.4 CSRF Protection

Cross-Site Request Forgery (CSRF) is an attack in which an attacker attempts to make a user's browser send an unwanted authenticated request to a website.

CSRF protection verifies that unsafe requests originate from an appropriately trusted context.

With Django REST Framework's `SessionAuthentication`, authenticated requests using unsafe HTTP methods require CSRF validation.

Unsafe methods include:

- POST
- PUT
- PATCH
- DELETE

GET requests should be used for retrieving information and should not perform state-changing operations.

**Important:** Disabling CSRF protection is not a proper solution to a missing CSRF token. The client and server must handle the required CSRF mechanism correctly.

### 4.5 JSON Web Tokens (JWT)

JWT is a token format commonly used for authentication and authorization workflows.

A JWT consists of three parts:

1. Header
2. Payload
3. Signature

The structure is:

`header.payload.signature`

The header generally specifies the token type and signing algorithm.

The payload contains claims, such as user identity and expiration information.

The signature helps verify that the token has not been modified.

**Important security facts:**

- JWT payloads are Base64URL-encoded, not automatically encrypted.
- Anyone who obtains a normal signed JWT can generally decode its payload.
- Sensitive information should not be placed in an ordinary JWT payload.
- JWT expiration and revocation require careful handling.
- A signed JWT is not automatically safe just because it has a signature.

### 4.6 Stateful vs Stateless Authentication

| Stateful authentication | Stateless authentication |
|---|---|
| Server maintains session state | Server can validate a token without maintaining a session record |
| Commonly uses session cookies | Commonly uses access tokens |
| Session can be invalidated server-side | Revocation requires additional design |
| Session storage is required | Token validation can be performed independently |

Neither approach is universally better. The appropriate choice depends on application requirements, security, scalability, and infrastructure.

### 4.7 API Keys

API keys are credentials used to identify or authorize applications and services.

They are commonly used for service-to-service communication and third-party API access.

Security considerations:

- Do not expose secret API keys in frontend code.
- Store secrets in environment variables or secret-management systems.
- Restrict permissions where possible.
- Rotate compromised keys.
- Avoid logging complete secret values.

API keys should not automatically be treated as a replacement for user authentication.

### 4.8 OAuth 2.0

OAuth 2.0 is an authorization framework that allows an application to obtain limited access to resources on behalf of a user.

Important components:

- Resource Owner
- Client
- Authorization Server
- Resource Server
- Access Token
- Scopes

Scopes define the permissions requested by a client.

For example, an application might request permission to read a user's profile without requesting permission to modify it.

### 4.9 OpenID Connect (OIDC)

OpenID Connect is an identity layer built on top of OAuth 2.0.

The distinction:

- OAuth 2.0 primarily handles delegated authorization.
- OpenID Connect adds standardized authentication and identity information.

OIDC introduces the ID Token, which contains claims about the authenticated user.

Do not confuse an ID Token with an Access Token:

- ID Token: provides information about the user's authentication.
- Access Token: grants access to protected resources.

### 4.10 Single Sign-On (SSO)

Single Sign-On allows a user to authenticate once with an identity provider and access multiple connected applications without independently logging in to each one.

SSO commonly uses protocols such as OpenID Connect and SAML.

Example:

A user signs in using an organization's identity provider and accesses multiple internal applications.

### 4.11 Role-Based Access Control (RBAC)

RBAC assigns permissions based on roles.

Example:

| Role | Permissions |
|---|---|
| Admin | Manage users and resources |
| Manager | Manage assigned resources |
| User | Access permitted personal resources |

The application checks a user's role before allowing a protected operation.

Object-level authorization is also important: a user should not be allowed to access another user's private resource merely by changing an ID in the request URL.

### 4.12 Multi-Factor Authentication (MFA)

MFA requires multiple independent authentication factors.

Common factor categories:

1. Something you know – password or PIN.
2. Something you have – security key or authenticator device.
3. Something you are – fingerprint or facial recognition.

Using two passwords does not necessarily constitute two-factor authentication because both belong to the same factor category.

## High-Level Design (HLD)

The application follows a layered architecture where the API client communicates with Django REST Framework, which handles authentication, permission checks and business logic. SQLite stores user and session information.

```mermaid
flowchart TD
    A["Client (Thunder Client)"]
    B["Django REST Framework"]
    C["Authentication Layer"]
    D["Permission Layer"]
    E["Accounts Application"]
    F[("SQLite Database")]

    A -->|"HTTP Requests / Cookies"| B
    B --> C
    C --> D
    D --> E
    E <-->|"User & Session Data"| F
    E --> B
    B -->|"JSON Responses"| A
```

**Main components:**

- **Client:** Sends registration, login and protected API requests.
- **Django REST Framework:** Handles incoming requests and responses.
- **Authentication Layer:** Verifies user identity using Django authentication and sessions.
- **Permission Layer:** Controls access to protected endpoints using DRF permissions.
- **Accounts Application:** Contains serializers, views and URL configurations.
- **SQLite:** Stores user information and database-backed sessions.

This diagram represents the current session-based implementation, not the planned JWT or OAuth integrations.

## 5. Authentication and Security Threats

The following security threats were studied during the project.

| Threat | Explanation | Possible defense |
|---|---|---|
| Brute-force attack | Repeatedly attempting passwords | Rate limiting and monitoring |
| Dictionary attack | Trying commonly used passwords | Strong password policies and rate limiting |
| Credential stuffing | Reusing leaked username-password combinations | MFA, rate limiting and breached-password checks |
| User enumeration | Discovering whether an account exists | Generic authentication error messages |
| Timing attacks | Inferring information from execution-time differences | Consistent verification paths and careful implementation |
| Session hijacking | Using a stolen session identifier | HTTPS, secure cookie settings and session invalidation |
| CSRF | Tricking an authenticated browser into sending unwanted requests | CSRF tokens and appropriate request validation |

### Generic Login Errors

Login APIs should avoid revealing whether a username or password was incorrect.

For example:

`Invalid username or password`

is preferable to separate responses such as:

- Username does not exist.
- Password is incorrect.

This reduces the information available to someone attempting user enumeration.

### Timing Attacks

An attacker may attempt to infer information by measuring how long an authentication operation takes.

For example, noticeably different processing times for existing and nonexistent usernames can reveal account information.

Possible defensive measures include consistent verification paths, appropriate password-hashing behavior, and rate limiting.

## 6. Project Implementation

The following features have been implemented and tested.

### 6.1 User Registration

**Endpoint:** `POST /api/register/`

The registration API accepts user details and validates them using `RegisterSerializer`.

Implementation highlights:

- Django REST Framework serializer validation.
- Email validation.
- Password field configured as write-only.
- Django's `create_user()` for secure password storage.
- Duplicate email validation.

A successfully registered user receives:

`201 Created`

### 6.2 User Login

**Endpoint:** `POST /api/login/`

The login API authenticates a user using Django's built-in authentication system.

Implementation highlights:

- `LoginSerializer` validates the incoming username and password fields.
- `authenticate()` verifies the supplied credentials.
- `login()` creates an authenticated Django session.
- Successful login returns a confirmation response.
- Invalid credentials return a generic error message.

Example request:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

Successful response:

```json
{
    "message": "Login successful"
}
```

### 6.3 Protected Profile API

**Endpoint:** `GET /api/profile/`

This endpoint demonstrates session-based authentication.

Implementation:

- Uses Django REST Framework's `IsAuthenticated` permission.
- Retrieves the authenticated user through `request.user`.
- Returns the authenticated user's username.

Example successful response:

```json
{
    "message": "You are authenticated!",
    "username": "your_username"
}
```

If an unauthenticated request is made, access is denied.

### 6.4 Authentication Flow

```mermaid
flowchart TD
    A[User] --> B[Registration API]
    B --> C[Serializer Validation]
    C --> D[Django create_user]
    D --> E[User Stored in Database]
    A --> F[Login API]
    F --> G[LoginSerializer]
    G --> H[authenticate]
    H --> I{Credentials Valid?}
    I -->|No| J[401 Unauthorized]
    I -->|Yes| K[login request user]
    K --> L[Session Created]
    L --> M[sessionid Cookie]
    M --> N[Protected Profile API]
    N --> O[IsAuthenticated]
    O --> P[request.user]
    P --> Q[Profile Response]
```

## 7. API Documentation

The current API endpoints are:

| Method | Endpoint | Purpose | Access |
|---|---|---|---|
| POST | `/api/register/` | Register a user | Public |
| POST | `/api/login/` | Authenticate a user | Public |
| GET | `/api/profile/` | Retrieve authenticated user's profile | Authenticated |

### Important HTTP Status Codes

| Status | Meaning | Example |
|---|---|---|
| 200 | OK | Successful login or profile retrieval |
| 201 | Created | Successful registration |
| 400 | Bad Request | Invalid serializer input |
| 401 | Unauthorized | Invalid login credentials |
| 403 | Forbidden | Permission or CSRF failure |

The exact response for unauthenticated requests can depend on the configured authentication classes and permission handling.

## 8. Database

The project currently uses SQLite for development.

Important Django tables include:

| Table | Purpose |
|---|---|
| `auth_user` | Stores user account information and password hashes |
| `django_session` | Stores database-backed session information |
| `auth_group` | Stores groups used for permission management |
| `auth_permission` | Stores Django permissions |
| `django_migrations` | Tracks applied migrations |

### Session Verification

A successful login was verified by inspecting the `django_session` table.

The session data includes information required by Django to identify the authenticated user.

The browser/API client retains the session cookie and sends it with subsequent requests.

## 9. API Testing

Thunder Client was used to test the APIs.

### Test 1: Registration

- Send a POST request to `/api/register/`.
- Provide valid registration data.
- Verify `201 Created`.
- Try registering an account using an existing email.
- Verify that duplicate email validation rejects the request.

### Test 2: Login

- Send a POST request to `/api/login/`.
- Provide valid username and password.
- Verify `200 OK`.
- Inspect the response headers for the session cookie.

### Test 3: Database Session

- Open the SQLite database.
- Locate the `django_session` table.
- Verify that a session record exists after login.

### Test 4: Protected Profile

- Login successfully.
- Retain the session cookie.
- Send a GET request to `/api/profile/`.
- Verify that the API returns the authenticated user's username.

### Test 5: Unauthenticated Access

- Remove the session cookie or use a fresh client.
- Send a GET request to `/api/profile/`.
- Verify that the request is rejected.

**Verified result:** The authenticated profile endpoint successfully returned the username associated with the session.

## 10. Security Considerations

The following practices are important for this project and future improvements:

- Never store plain-text passwords.
- Use Django's built-in password hashing.
- Never expose passwords in API responses.
- Use generic login failure messages.
- Protect private endpoints with authentication and permissions.
- Keep session identifiers confidential.
- Use HTTPS in production.
- Configure secure, HTTP-only session cookies appropriately.
- Preserve CSRF protection for session-authenticated requests.
- Apply rate limiting to sensitive authentication endpoints.
- Validate and sanitize incoming data.
- Avoid exposing secrets in source code or Git repositories.

The current implementation is a learning and development project, not a production-ready authentication service.

## 11. Concepts Studied vs Implementation Status

| Concept / Feature | Status |
|---|---|
| Authentication vs Authorization | Studied |
| Password hashing and salting | Implemented using Django's user creation system |
| Registration API | Implemented and tested |
| Serializer validation | Implemented |
| Login API | Implemented and tested |
| Session authentication | Implemented and tested |
| Cookies and session IDs | Implemented and verified |
| Database-backed sessions | Verified |
| Protected API endpoints | Implemented and tested |
| CSRF protection | Studied and encountered during testing |
| JWT structure and claims | Studied |
| Stateful vs stateless authentication | Studied |
| API keys | Studied |
| OAuth 2.0 | Studied |
| OpenID Connect | Studied |
| Single Sign-On | Studied |
| Role-Based Access Control | Studied |
| Object-level permissions | Studied |
| MFA | Studied |
| Brute-force and dictionary attacks | Studied |
| User enumeration and timing attacks | Studied |
| Logout API | Planned |
| JWT implementation | Planned |
| RBAC implementation | Planned |
| OAuth/OIDC integration | Planned |

## 12. Setup and Execution

### Prerequisites

- Python
- pip
- Git

### Clone the repository

```bash
git clone <your-repository-url>
cd under-the-hood/02-authentication-authorization
```

### Create a virtual environment

Windows:

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

### Install dependencies

```bash
pip install django djangorestframework
```

### Apply migrations

```bash
python manage.py migrate
```

### Start the development server

```bash
python manage.py runserver
```

The development server will be available at:

`http://127.0.0.1:8000/`

### Run system checks

```bash
python manage.py check
```

## 13. Future Improvements

The following improvements are planned as the project evolves:

1. Implement a logout API using Django's `logout()` function.
2. Verify that an invalidated session cannot access protected endpoints.
3. Explore role-based access control using Django Groups and Permissions.
4. Implement object-level authorization.
5. Explore JWT-based authentication.
6. Understand token expiration, refresh tokens and revocation.
7. Explore OAuth 2.0 and OpenID Connect integration.
8. Study SSO implementation.
9. Add rate limiting to authentication endpoints.
10. Improve automated API testing.
11. Explore Redis as a session storage backend.
12. Add production-oriented security configurations.

## 14. Learning Approach

This project follows a build-and-understand approach:

- Learn the underlying security concept.
- Understand why the mechanism exists.
- Implement a small working feature.
- Test successful and unsuccessful scenarios.
- Inspect the database and HTTP requests.
- Debug unexpected behavior.
- Document the implementation and lessons learned.

The goal is not just to make authentication work, but to understand what happens behind every request.

---

**Project:** Under-the-Hood

**Module:** 02 - Authentication and Authorization

**Focus:** Backend Engineering | Django | REST APIs | Web Security

**Status:** Session-based registration, login and protected profile APIs implemented and tested. Further authentication and authorization features are planned.