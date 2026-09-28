# Development Log

Version: v0.2.0

---

# Introduction

This document records the chronological development of Omnivyra AI.

Rather than serving as a changelog, this log explains the engineering decisions, implementation milestones, challenges encountered, and lessons learned throughout development.

The objective is to provide historical context for future contributors and maintainers.

---

# Sprint 1 — Project Initialization

## Objective

Establish the backend project structure and development environment.

## Completed

- Initialized Flask application
- Configured virtual environment
- Installed project dependencies
- Implemented application factory pattern
- Created environment configuration
- Configured PostgreSQL connection
- Integrated Flask extensions

## Deliverables

- Flask project structure
- Environment configuration
- Database connectivity

---

# Sprint 2 — Authentication System

## Objective

Implement secure user authentication.

## Completed

- User model
- Password hashing with Flask-Bcrypt
- Registration endpoint
- Login endpoint
- JWT authentication
- Protected routes

## Challenges

### Pylance Errors

Initial implementation generated undefined variable warnings due to incorrect method structure.

Solution

Refactored the authentication service and corrected function scope.

---

### Missing Password Method

Issue

```
AttributeError:
User object has no attribute set_password
```

Solution

Implemented password helper methods inside the User model.

---

## Lessons Learned

Business logic should remain inside service classes rather than route handlers.

---

# Sprint 3 — Database Architecture

## Objective

Create a scalable persistence layer.

## Completed

- Repository Pattern
- BaseModel
- UUID primary keys
- Automatic timestamps
- Generic model serialization

## Design Decisions

Repositories isolate SQLAlchemy operations from business logic.

The BaseModel centralizes functionality shared by all models.

---

# Sprint 4 — Supabase Integration

## Objective

Store uploaded PDF files outside PostgreSQL.

## Completed

- Supabase client
- Storage bucket
- Storage service
- Unique file naming
- Upload validation

---

## Challenges

### DNS Resolution

Issue

```
Temporary failure in name resolution
```

Cause

The PostgreSQL hostname could not be resolved.

Solution

Verified DNS configuration, network connectivity and corrected database connection settings.

---

### Storage Authorization

Issue

```
403 Unauthorized

new row violates row-level security policy
```

Cause

Supabase Storage bucket permissions blocked uploads.

Solution

Configured Storage policies correctly for authenticated uploads.

---

## Lessons Learned

Database authentication and Storage authorization are independent systems within Supabase.

---

# Sprint 5 — Paper Upload Pipeline

## Objective

Allow authenticated users to upload research papers.

## Completed

- Upload endpoint
- Storage service
- Paper service
- Repository integration
- Metadata persistence

## Upload Flow

```
Client

↓

JWT Authentication

↓

Storage Upload

↓

Metadata Storage

↓

Response
```

---

## Challenges

### Missing Blueprint

Issue

404 Not Found

Cause

Paper routes had not been registered.

Solution

Registered the blueprint during application initialization.

---

### Repository Error

Issue

```
TypeError

db.session.add() missing required positional argument
```

Cause

Repository attempted to call add() without passing the model instance.

Solution

Corrected repository implementation.

---

# Sprint 6 — PDF Processing

## Objective

Automatically extract document text.

## Completed

- PyMuPDF integration
- PDFService
- Text extraction
- Text persistence

---

## Pipeline

```
Upload

↓

Read Bytes

↓

PyMuPDF

↓

Extract Text

↓

Store in Database
```

---

## Lessons Learned

AI systems require structured text rather than binary PDF documents.

Extracting text during upload significantly reduces future processing costs.

---

# Sprint 7 — Database Evolution

## Objective

Prepare the database for AI processing.

## Completed

Added

```
Paper.extracted_text
```

Migration executed successfully.

---

## Challenges

### Migration Failure

Issue

```
Target database is not up to date
```

Cause

Pending migration.

Solution

Executed outstanding upgrades.

---

### NOT NULL Migration

Issue

```
column contains null values
```

Cause

Existing records prevented adding a required column.

Solution

Made the new column nullable during migration.

---

# Sprint 8 — Documentation

## Objective

Produce professional project documentation.

## Completed

- README
- Architecture documentation
- Database documentation
- API documentation
- Development log
- Changelog

---

# Major Design Decisions

## Repository Pattern

Chosen to separate persistence logic from business logic.

Benefits

- Maintainability
- Testability
- Reusability

---

## Service Layer

Chosen to keep Flask routes lightweight.

Routes only coordinate requests.

Business logic resides in dedicated services.

---

## UUID Primary Keys

Chosen for scalability and security.

---

## Supabase Storage

Chosen to separate document storage from relational data.

---

## PyMuPDF

Chosen for fast, accurate PDF text extraction.

---

# Current Status

Completed

- Authentication
- PostgreSQL
- JWT
- BaseModel
- Repository Pattern
- PDF Upload
- Supabase Storage
- Metadata Storage
- PDF Text Extraction
- Documentation

---

# Remaining Work

- Text chunking
- Embedding generation
- Vector database
- Semantic search
- AI chat
- AI summaries
- Citation generation
- OCR
- Background task queue
- Production deployment

---

# Lessons Learned

Throughout development, several principles became clear.

- Separate responsibilities early.
- Build reusable components.
- Keep routes lightweight.
- Use repositories to isolate persistence.
- Validate uploads before storage.
- Treat documentation as part of the product.
- Solve infrastructure issues methodically before assuming application bugs.

---

# Version History

v0.1.0

Foundation release

- Authentication
- Database
- Configuration

v0.2.0

Foundation expansion

- Storage
- Upload pipeline
- PDF extraction
- Documentation