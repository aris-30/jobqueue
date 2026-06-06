# jobqueue

Simple FastAPI job queue with background workers and scheduled cleanup.

This is my first backend project where I'm building everything myself: API endpoints, a worker loop, scheduling, and a small database layer. I'm using it as a way to learn how background processing works under the hood instead of relying on big frameworks.

## What I'm learning

- How to design clean API routes
- How to run background tasks without blocking the server
- How to schedule recurring jobs (cleanup, retries, etc.)
- How to structure a small backend project in a maintainable way

## Features

- Submit jobs through an HTTP API
- Background worker processes tasks
- Scheduled cleanup of old jobs
- Persistent storage for job data

## Tech stack

- FastAPI
- SQLAlchemy
- APScheduler
- SQLite

## Running the app

```bash
uvicorn app.main:app --reload
