# Database Design

Version: v0.2.0

---

# Overview

Omnivyra AI uses PostgreSQL as its primary relational database.

The database stores structured application data, while uploaded PDF documents are stored separately in Supabase Storage.

This separation allows the application to scale independently for structured data and file storage.

---

# Database Architecture

                PostgreSQL

        ┌──────────────┐
        │    Users     │
        └──────┬───────┘
               │
               │ One User
               │
               ▼
        ┌──────────────┐
        │    Papers    │
        └──────┬───────┘
               │
       Future Relations
               │
        ┌──────┴───────────────┐
        ▼                      ▼

      Chats               Summaries

---

# Design Principles

The database was designed around several principles.

## UUID Primary Keys

Every table uses UUIDs instead of auto-incrementing integers.

Advantages

- Harder to guess IDs
- Better security
- Easier database merging
- Suitable for distributed systems

Example

```
550e8400-e29b-41d4-a716-446655440000
```

---

## Audit Columns

Every model inherits BaseModel.

Automatically provided fields

- id
- created_at
- updated_at

This keeps all tables consistent.

---

# BaseModel

Inherited by all models.

Fields

| Field | Type | Purpose |
|--------|------|---------|
| id | UUID | Primary Key |
| created_at | DateTime | Creation timestamp |
| updated_at | DateTime | Last modification timestamp |

Methods

- save()
- delete()
- to_dict()

---

# User Model

Purpose

Represents an authenticated user.

Typical Fields

| Field | Description |
|--------|-------------|
| id | UUID |
| email | User email |
| username | Display username |
| password_hash | Hashed password |
| created_at | Account creation |
| updated_at | Last update |

Relationships

One User

↓

Many Papers

---

# Paper Model

Purpose

Stores uploaded research paper metadata.

Fields

| Field | Description |
|--------|-------------|
| id | UUID |
| user_id | Owner |
| title | Original filename/title |
| file_name | Generated UUID filename |
| storage_path | Location in Supabase |
| file_size | Size in bytes |
| upload_status | Upload state |
| extracted_text | Full extracted PDF text |
| created_at | Upload date |
| updated_at | Last update |

---

# Why extracted_text?

Instead of extracting text every time an AI request is made, Omnivyra extracts the text once during upload.

Advantages

- Faster AI responses
- Lower CPU usage
- Reduced storage API calls
- Easier indexing
- Ready for semantic search

---

# Chat Model

Purpose

Stores future conversations between users and AI.

Expected Data

- question
- answer
- paper_id
- timestamps

Status

Prepared for future implementation.

---

# Summary Model

Purpose

Stores AI-generated summaries.

Expected Data

- paper_id
- summary
- model_used
- created_at

Status

Prepared for future implementation.

---

# Relationships

Current

User

↓

Paper

Future

User

↓

Paper

↓

Chat

↓

Summary

This structure allows one uploaded paper to have many conversations and multiple generated summaries.

---

# Storage Strategy

Database

Stores

- metadata
- ownership
- extracted text
- timestamps

Supabase Storage

Stores

- PDF file

This prevents large binary files from occupying relational storage.

---

# Migration Strategy

Schema changes are managed using Alembic.

Workflow

```
Modify Model

↓

flask db migrate

↓

Review Migration

↓

flask db upgrade
```

Never edit production tables manually.

---

# Future Database Expansion

Planned Tables

Chunks

Stores document chunks.

Embeddings

Stores vector embeddings.

Conversations

Stores chat history.

Bookmarks

Saved papers.

Tags

Paper categorization.

Collections

User-defined folders.

Organizations

Multi-user workspaces.

Notifications

System notifications.

---

# Database Scaling

Current

Single PostgreSQL instance.

Future

Possible improvements

- Read replicas
- Connection pooling
- Table indexing
- Partitioning
- Vector database integration

---

# Backup Strategy

Recommended

- Daily PostgreSQL backup
- Weekly full snapshot
- Supabase Storage backup
- Migration version control

---

# Current Schema Status

Implemented

✅ User

✅ Paper

✅ BaseModel

Prepared

✅ Chat

✅ Summary

Planned

⬜ Embeddings

⬜ Chunks

⬜ Conversations

⬜ Organizations

⬜ Collections

⬜ Bookmarks