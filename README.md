# API-POC

A FastAPI application for learning and practice. This repository contains various API endpoints and services for experimentation and skill development.

## Description

This is a FastAPI-based application that serves as a playground for different API implementations, learning exercises, and practice projects. The application includes various endpoints and services that can be extended and modified as needed.

## Features

- FastAPI framework
- Health check endpoint
- Time-based services
- Docker support

## Getting Started

### Prerequisites

- Python 3.11
- pip

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`

### Docker

Build the Docker image:
```bash
docker build -t api-poc .
```

Run the container:
```bash
docker run -p 8000:8000 api-poc
```

## Testing

Run tests with pytest:
```bash
pytest tests/ -v
```

