# API Documentation

Version: v0.2.0

---

# Overview

Omnivyra AI exposes a RESTful API that allows clients to authenticate users, upload research papers and, in future versions, interact with AI-powered document analysis.

All endpoints currently return JSON responses.

Base URL

```
http://localhost:5000/api/v1
```

Production

```
https://your-domain.com/api/v1
```

---

# Response Format

Every endpoint follows the same response structure.

Success

```json
{
    "success": true,
    "message": "Operation successful",
    "data": {}
}
```

Failure

```json
{
    "success": false,
    "message": "Description of error"
}
```

---

# Authentication

Omnivyra uses JWT Authentication.

Protected endpoints require:

```
Authorization: Bearer <access_token>
```

Example

```
Authorization: Bearer eyJhbGciOiJIUzI1Ni...
```

---

# Authentication Endpoints

## Register User

### Endpoint

```
POST /auth/register
```

---

### Description

Creates a new user account.

---

### Request

```json
{
    "username": "john",
    "email": "john@example.com",
    "password": "Password123"
}
```

---

### Success Response

```json
{
    "success": true,
    "message": "User registered successfully",
    "data": {
        "id": "...",
        "username": "john",
        "email": "john@example.com"
    }
}
```

---

### Possible Errors

409

```json
{
    "success": false,
    "message": "Email already exists"
}
```

400

Missing required fields.

---

# Login

### Endpoint

```
POST /auth/login
```

---

### Description

Authenticates a user and returns a JWT access token.

---

### Request

```json
{
    "email": "john@example.com",
    "password": "Password123"
}
```

---

### Success Response

```json
{
    "success": true,
    "message": "Login successful",
    "access_token": "..."
}
```

---

### Errors

401

Invalid credentials

---

# Paper Endpoints

## Upload Paper

### Endpoint

```
POST /papers/upload
```

Authentication Required

Yes

---

### Headers

```
Authorization: Bearer <token>
```

---

### Body

Multipart Form Data

```
file : research.pdf
```

---

### Process

1. Validate file

2. Generate UUID filename

3. Upload to Supabase Storage

4. Extract PDF text

5. Save metadata

6. Save extracted text

7. Return response

---

### Success Response

```json
{
    "success": true,
    "message": "Paper uploaded successfully",
    "data": {
        "id": "...",
        "title": "...",
        "storage_path": "...",
        "file_size": 250331
    }
}
```

---

### Possible Errors

400

```json
{
    "success": false,
    "message": "No file provided"
}
```

---

400

```json
{
    "success": false,
    "message": "Only PDF files are allowed."
}
```

---

401

```json
{
    "success": false,
    "message": "Missing Authorization Header"
}
```

---

500

Unexpected server error.

---

# Upload Pipeline

```
Client

↓

POST /papers/upload

↓

Authentication

↓

PaperService

↓

StorageService

↓

Supabase Storage

↓

PDFService

↓

PaperRepository

↓

Database

↓

Response
```

---

# Status Codes

| Code | Meaning |
|-------|----------|
| 200 | Successful request |
| 201 | Resource created |
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Resource not found |
| 409 | Conflict |
| 500 | Internal server error |

---

# Versioning

Current Version

```
/api/v1
```

Future

```
/api/v2
```

Breaking changes will always introduce a new API version.

---

# Planned Endpoints

Authentication

```
POST /auth/register
POST /auth/login
POST /auth/logout
POST /auth/refresh
```

Users

```
GET /users/profile
PUT /users/profile
DELETE /users/profile
```

Papers

```
POST /papers/upload
GET /papers
GET /papers/<id>
DELETE /papers/<id>
PUT /papers/<id>
```

AI

```
POST /ai/chat
POST /ai/summary
POST /ai/search
POST /ai/keywords
POST /ai/citations
```

Administration

```
GET /admin/users
GET /admin/papers
GET /admin/statistics
```

---

# Testing

Recommended tools

- Postman
- Bruno
- Insomnia

For automated testing, future versions will include pytest-based API integration tests.

---

# API Design Principles

The Omnivyra API follows these principles:

- RESTful routing
- Stateless authentication
- JSON responses
- Consistent error handling
- Service-layer business logic
- Repository-based database access
- Versioned endpoints