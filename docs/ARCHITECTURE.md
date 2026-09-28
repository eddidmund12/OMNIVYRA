# Omnivyra AI Architecture

Version: v0.2.0

---

# Overview

Omnivyra AI follows a layered backend architecture designed to separate responsibilities and improve maintainability, scalability and testability.

Instead of placing business logic inside Flask routes, the application delegates responsibilities to dedicated service and repository layers.

Current Architecture:

                Client
                   │
                   ▼
          Flask REST API Layer
                   │
                   ▼
           Business Services
                   │
                   ▼
            Repository Layer
                   │
          ┌────────┴────────┐
          ▼                 ▼
   PostgreSQL         Supabase Storage

---

# Architectural Principles

The project is built around several software engineering principles.

## Separation of Concerns

Each layer performs only one responsibility.

API
- Handles HTTP requests and responses.

Services
- Contains business logic.

Repositories
- Handles database operations.

Models
- Represents database entities.

Utilities
- Contains reusable helper functions.

---

## Single Responsibility Principle

Each class should have one reason to change.

Example:

StorageService

Responsible only for:

- validating uploads
- generating storage paths
- uploading files to Supabase

It does NOT:

- authenticate users
- save papers
- extract PDF text

Those belong elsewhere.

---

# Project Structure

app/

├── api/

Handles HTTP endpoints.

Examples

- auth.py
- papers.py
- ai.py
- user.py

---

├── models/

Contains SQLAlchemy models.

Current models include

- User
- Paper
- Chat
- Summary
- BaseModel

---

├── repositories/

Database abstraction layer.

Current repositories

- UserRepository
- PaperRepository

Purpose

Keeps SQLAlchemy queries outside business logic.

---

├── services/

Contains business logic.

Current services

- AuthService
- PaperService
- StorageService
- PDFService
- GeminiService

Each service performs one business function.

---

├── middleware/

Authentication helpers.

---

├── constants/

Application-wide constants and enums.

Examples

- UploadStatus
- Supported file types

---

├── utils/

Reusable helper functions.

Examples

- filename generation
- file validation

---

# Request Lifecycle

Example:

User uploads a paper.

Client

↓

POST /api/v1/papers/upload

↓

papers.py

↓

PaperService.upload()

↓

StorageService.upload_pdf()

↓

Supabase Storage

↓

PDFService.extract_text()

↓

PaperRepository.create()

↓

PostgreSQL

↓

Response

---

# Why Services?

Without services:

Route

↓

Database

↓

Storage

↓

AI

↓

Response

Everything becomes mixed together.

With services:

Route

↓

Service

↓

Repository

↓

Database

Cleaner.

Easier to maintain.

Easier to test.

---

# Repository Pattern

Repositories isolate database operations.

Instead of:

db.session.add(...)

inside every service,

the service simply calls:

PaperRepository.create()

Advantages

- reusable
- testable
- centralized
- easier to replace ORM later

---

# BaseModel

Every model inherits BaseModel.

Shared functionality

- UUID primary key
- created_at
- updated_at
- save()
- delete()
- to_dict()

This eliminates duplicated code.

---

# Storage Flow

User Upload

↓

Validate PDF

↓

Generate UUID filename

↓

Upload to Supabase Storage

↓

Return metadata

↓

PaperService

↓

Database

---

# PDF Processing Flow

PDF Upload

↓

Read bytes

↓

PyMuPDF

↓

Extract Text

↓

Return String

↓

Save to Paper.extracted_text

---

# Authentication Flow

Register

↓

Hash password

↓

Store user

↓

Login

↓

Verify password

↓

Generate JWT

↓

Protected endpoints

---

# Current Technology Stack

Language

Python 3.13

Framework

Flask

Database

PostgreSQL

ORM

SQLAlchemy

Authentication

JWT

Password Hashing

Flask-Bcrypt

Storage

Supabase Storage

PDF Processing

PyMuPDF

Database Migration

Alembic

---

# Design Decisions

Repository Pattern

Chosen to isolate SQLAlchemy from business logic.

Service Layer

Chosen to separate HTTP handling from application logic.

UUID Keys

Chosen to prevent predictable IDs and improve scalability.

Supabase Storage

Chosen to store documents separately from relational data.

PyMuPDF

Chosen for speed and accuracy when extracting text from PDF documents.

---

# Future Architectural Expansion

The current architecture is designed to support additional AI modules without restructuring the project.

Planned additions

- OCR Service
- Embedding Service
- Chunking Service
- Vector Database Repository
- Chat Service
- AI Search Service
- Citation Service
- Background Worker

The existing layered architecture allows these modules to be integrated with minimal changes to the current codebase.