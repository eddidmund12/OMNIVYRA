# CODING_STANDARDS.md

Version: v0.2.0

---

# Purpose

This document defines the coding conventions, architectural guidelines, and development practices used throughout Omnivyra AI.

Every contributor should follow these standards to maintain consistency across the project.

---

# Project Philosophy

Omnivyra follows three core principles:

- Readability over cleverness
- Separation of concerns
- Reusable components

Code should always be written so another developer can understand it quickly.

---

# Folder Responsibilities

## api/

Contains only HTTP request handling.

Allowed

- Request validation
- Calling services
- Returning JSON responses

Not Allowed

- Database queries
- Business logic
- File processing
- AI prompts

---

## services/

Contains all business logic.

Examples

- Authentication
- Paper upload
- AI processing
- Storage
- PDF extraction

Services may call:

- repositories
- utilities
- external APIs

---

## repositories/

Contains only database operations.

Repositories should never contain business logic.

Example

Good

UserRepository.create()

Bad

Checking passwords inside repositories.

---

## models/

Defines SQLAlchemy models.

Models should contain:

- fields
- relationships
- simple helper methods

Avoid placing application logic inside models.

---

## utils/

Reusable helper functions.

Examples

- filename generation
- validation
- formatting

Utilities should not access the database.

---

# Naming Conventions

## Variables

Use snake_case.

Good

```
user_id
paper_title
storage_path
```

Bad

```
UserID
paperTitle
StoragePath
```

---

## Functions

Use descriptive verbs.

Good

```
extract_text()
upload_pdf()
generate_summary()
validate_file()
```

Avoid generic names like

```
process()
run()
execute()
```

unless their purpose is obvious.

---

## Classes

Use PascalCase.

Examples

```
UserRepository
PaperService
StorageService
PDFService
```

---

## Constants

Use UPPER_CASE.

```
MAX_FILE_SIZE

SUPPORTED_FILE_TYPES

JWT_EXPIRES
```

---

# API Standards

Every endpoint should return the same response structure.

Success

```json
{
    "success": true,
    "message": "...",
    "data": {}
}
```

Failure

```json
{
    "success": false,
    "message": "..."
}
```

Avoid returning plain strings or inconsistent keys.

---

# Error Handling

Never expose internal exceptions to clients.

Instead of

```
Exception: database connection failed
```

Return

```
{
    "success": false,
    "message": "Unable to process request."
}
```

Log detailed errors internally for debugging.

---

# Service Pattern

Each service should perform one responsibility.

Example

StorageService

Responsibilities

- validate file
- upload file
- return metadata

Should NOT

- authenticate users
- query unrelated tables
- generate AI summaries

---

# Repository Pattern

Repositories are responsible for persistence only.

Example

```
PaperRepository.create()

PaperRepository.get_by_id()

PaperRepository.delete()
```

Repositories should never contain HTTP or AI logic.

---

# Model Standards

Every model should inherit BaseModel.

Benefits

- UUID primary key
- timestamps
- save()
- delete()
- to_dict()

Do not duplicate these features in individual models.

---

# Documentation

Every public class should include a short docstring.

Example

```python
class StorageService:
    """Handles file validation and uploads to Supabase Storage."""
```

Complex methods should also include concise docstrings explaining:

- purpose
- parameters
- return value

---

# Commit Messages

Use clear, descriptive commit messages.

Good

```
Add PDF extraction service

Implement JWT authentication

Refactor paper repository

Add Supabase storage integration
```

Avoid

```
update

fixed

changes

done
```

---

# Branch Strategy

Recommended workflow

```
main

↓

develop

↓

feature/pdf-upload

↓

feature/ai-summary

↓

bugfix/storage
```

For solo development, working directly on `main` is acceptable during the early stages, but feature branches are recommended as the project grows.

---

# Testing

Every new feature should be tested before merging.

Minimum checks

- endpoint works
- database updated correctly
- error handling verified
- authentication enforced where required

Future versions should include automated tests with pytest.

---

# Security

Never commit

- .env
- API keys
- JWT secrets
- database passwords
- service role keys

Always validate

- uploaded files
- request data
- JWT tokens

---

# Code Reviews

Before committing, ask:

- Is the code readable?
- Is there duplicate logic?
- Can this function be reused?
- Does it follow the service/repository pattern?
- Have I documented non-obvious decisions?

---

# Guiding Principle

Every line of code added to Omnivyra should make the project easier to maintain, extend, and understand.