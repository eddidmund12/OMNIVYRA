# Omnivyra AI

> Intelligent Research Paper Analysis Platform powered by Artificial Intelligence.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-blue)
![Supabase](https://img.shields.io/badge/Supabase-Storage-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## Overview

Omnivyra AI is an intelligent document analysis platform designed to help researchers, students, professionals and organizations upload research papers and interact with them using Artificial Intelligence.

Unlike traditional document storage systems, Omnivyra extracts document content during upload, preparing every paper for AI-powered search, summarization and question answering.

Current Version:

**v0.2.0 — Foundation Release**

---

## Current Features

- User Registration
- JWT Authentication
- Secure Password Hashing
- PDF Upload
- Supabase Storage Integration
- PostgreSQL Database
- SQLAlchemy ORM
- Repository Pattern
- Service Layer Architecture
- Automatic PDF Text Extraction
- Paper Metadata Storage
- Reusable BaseModel

---

## Tech Stack

Backend

- Flask
- SQLAlchemy
- Flask-Migrate
- Flask-JWT-Extended
- Flask-Bcrypt

Database

- PostgreSQL

Storage

- Supabase Storage

PDF Processing

- PyMuPDF

Authentication

- JWT

---

## Project Architecture

Client

↓

Flask REST API

↓

Services

↓

Repositories

↓

PostgreSQL

↓

Supabase Storage

---

## Roadmap

- AI Summaries
- AI Chat
- Semantic Search
- Embeddings
- OCR
- Citation Generator
- Multi-document Analysis
- Team Collaboration

---

## Installation

```bash
git clone https://github.com/<your-username>/omnivyra-ai.git

cd omnivyra-ai

python -m venv .venv

pip install -r requirements.txt

flask db upgrade

python run.py
```

---

## Documentation

See the `/docs` directory for complete technical documentation.

---

## License

MIT License