# Price API — FastAPI

A REST API built with FastAPI serving vegetable market price data.
Built as part of a full stack learning project connecting Python backend to React frontend.

## Tech Stack
- **Python** + **FastAPI** — REST API framework
- **Pydantic** — data validation and schemas
- **Uvicorn** — ASGI server
- **JSON file storage** — lightweight data persistence

## Project Structure
```
api-test/
├── main.py              # App entry point, CORS, router registration
├── data/
│   └── prices.json      # Data storage
└── app/
    ├── routes/
    │   └── price.py     # CRUD endpoints
    ├── schemas.py        # Pydantic models
    └── storage.py        # Load/save data
```
## Run Locally
```bash
pip install fastapi uvicorn
python -m uvicorn main:app --reload
```

Visit http://127.0.0.1:8000/docs for interactive Swagger documentation.

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api-test/v1/price/` | Get all prices |
| POST | `/api-test/v1/price/` | Create new price |
| GET | `/api-test/v1/price/{id}` | Get price by ID |
| PUT | `/api-test/v1/price/{id}` | Update price |
| DELETE | `/api-test/v1/price/{id}` | Delete price |
| GET | `/health` | Health check |

## Key Features
- Full CRUD operations
- Pydantic validation with Field constraints
- UUID-based IDs
- PriceStatus enum (open, in_progress, closed)
- Cross-field validation (max_price must be greater than min_price)
- CORS configured for React frontend

## Developer
Sushmita Shrestha — [github.com/sshrestha000](https://github.com/sshrestha000)
