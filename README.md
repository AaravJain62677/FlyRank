# FlyRank AI — Task Collection

A collection of small backend/task exercises completed as part of the FlyRank AI Backend Enginner internship track.

## Tasks

### 1. Minimal FastAPI Backend
A minimal backend server with two JSON endpoints, demonstrating the basic HTTP request → response loop.

**Endpoints**
| Route   | Method | Description                          |
|---------|--------|--------------------------------------|
| `/`     | GET    | Returns a simple hello world message |
| `/time` | GET    | Returns the current server UTC time  |

**Run locally**
```bash
pip install -r requirements.txt
uvicorn api_endpoint:app --reload
```

Server runs at `http://127.0.0.1:8000`

**Test it**
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/time
```

Or open in browser:
- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/time`
- `http://127.0.0.1:8000/docs` (interactive Swagger UI)

---

*More tasks will be added to this collection as they're completed.*

## Tech Stack
- Python
- FastAPI
- Uvicorn

## Author
Aarav Jain — [GitHub](https://github.com/AaravJain62677)
