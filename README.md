# How to run the application

To run the application in your local system, it is assumed that you have the docker application installed.  
You may need to login to the docker hub using  

```bash
docker login
```

Copy the `.env-local` to a new file `.env` because the docker compose accepts the `.env` file as an input for the environment variables.

After logging in, simply run the following command:

```bash
docker compose build
docker compose up
```

# Task Approval Workflow API

This project implements a simple FastAPI service for handling approval workflows for different task types.

## Architecture

The project follows a layered architecture:

Router &rarr; Controller &rarr; Repository

### Router
Handles HTTP requests and responses. The router layer is intentionally thin and delegates logic to controllers.

### Controller
Contains business logic including validation, status transitions, and orchestration of repository operations.

### Repository
Handles data persistence. In this implementation it uses an in-memory dictionary but database can be used instead with the right implementation

## Polymorphic Task Types

Three task types are implemented:

- DataAccessTask
- ResourceProvisionTask
- ConfigChangeTask

Each task type has its own schema and validation rules.

Polymorphism is implemented using Pydantic models with a `type` discriminator field.

## Endpoints

POST `/tasks`  
Create a new task

GET `/tasks/{id}`  
Retrieve task details

PATCH `/tasks/{id}/approve`  
Approve a task

PATCH `/tasks/{id}/reject`  
Reject a task

## Status Flow

PENDING &rarr; APPROVED  
PENDING &rarr; REJECTED

Any other transitions are rejected.

## Tests

Tests cover:

- Task creation
- Approval flow
- Rejection flow
- Invalid state transition

## Production Improvements

For a production system the following improvements would be implemented:

- Persistent database (PostgreSQL)
- Redis caching layer
- Authentication and authorization (JWT/OAuth2)
- Improved Dockerfile with required packages and certificates
- Background workers for async approvals
- Logging and monitoring
- API versioning
