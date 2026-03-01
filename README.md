# BookMyShow Python Implementation

A Python/FastAPI implementation of the BookMyShow movie ticket booking system, replicating the Java Spring Boot application.

## Features

- Movie management with Elasticsearch search
- Theatre/Screen/Show management
- Ticket booking with seat selection
- Multi-database user storage (MongoDB)
- Payment integration (Paytm, PhonePe)
- Redis caching
- User context propagation

## Project Structure

```
BookMyShow-python/
├── app/
│   ├── config/          # Configuration and database setup
│   ├── models/          # Pydantic models (entities)
│   ├── schemas/         # DTOs
│   ├── repositories/    # Data access layer
│   ├── services/        # Business logic
│   ├── controllers/      # REST API endpoints
│   ├── middleware/       # User context filter
│   ├── exceptions/       # Exception handling
│   ├── payment/          # Payment providers
│   └── utils/            # Helper functions
├── tests/                # Unit tests
├── requirements.txt      # Dependencies
└── README.md
```

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Ensure MongoDB, Redis, and Elasticsearch are running locally

## Running the Application

### Development
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Endpoints

### Admin Endpoints
- `POST /admin/movie` - Add a new movie
- `POST /admin/theatre` - Add a new theatre
- `POST /admin/screen` - Add a new screen
- `POST /admin/show` - Add a new show

### User Endpoints
- `POST /user/signup` - User registration
- `GET /user/movies` - Get all movies
- `GET /user/movie?query=<id>` - Search movie by ID
- `GET /user/shows?id=<movie_id>` - Get shows for a movie
- `POST /user/book-tickets` - Book tickets
- `GET /user/tickets` - Get user's tickets
- `DELETE /user/cancel-tickets?id=<ticket_id>` - Cancel a ticket
- `POST /user/db-config` - Set database configuration

### Config Endpoints
- `GET /config/db-type?dbType=<type>` - Get config by database type
- `GET /config/get-by-type-and-hashId?dbType=<type>&hashId=<id>` - Get config by type and hash ID

## Running Tests

```bash
pytest tests/ -v
```

## Technology Stack

- **FastAPI** - Web framework
- **Pydantic** - Data validation
- **PyMongo** - MongoDB driver
- **Motor** - Async MongoDB driver
- **Elasticsearch** - Search engine
- **Redis** - Caching
- **httpx** - HTTP client
- **pytest** - Testing
