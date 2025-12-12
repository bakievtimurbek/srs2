# API Testing Examples - Library Management System

## Running Tests

### Automated Tests (pytest)

```bash
# Install test dependencies
cd backend
pip install -r requirements-test.txt

# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py -v
```

---

## Manual Testing with curl

### 1. Health Check

```bash
curl http://localhost:8000/health
```

Expected: `{"status":"healthy"}`

---

### 2. Authentication

#### Register New User
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "testuser@example.com",
    "name": "Test User",
    "password": "password123"
  }'
```

Expected: Returns `access_token`

#### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@library.com",
    "password": "admin123"
  }'
```

**Save the token:**
```bash
TOKEN="paste_your_token_here"
```

#### Get Current User
```bash
curl http://localhost:8000/users/me \
  -H "Authorization: Bearer $TOKEN"
```

---

### 3. Books

#### Get All Books
```bash
curl http://localhost:8000/books
```

#### Search Books
```bash
# Search by title/author
curl "http://localhost:8000/books?search=Harry"

# Filter by genre
curl "http://localhost:8000/books?genre=Fantasy"

# Filter by year
curl "http://localhost:8000/books?year=1997"

# Combined filters
curl "http://localhost:8000/books?genre=Fantasy&year=1937"
```

#### Get Specific Book
```bash
curl http://localhost:8000/books/1
```

#### Create Book (Admin Only)
```bash
curl -X POST http://localhost:8000/books \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "New Book",
    "author": "New Author",
    "year": 2024,
    "genre": "Fiction",
    "isbn": "978-1234567890",
    "description": "A new book description",
    "is_offline": false
  }'
```

#### Update Book (Admin Only)
```bash
curl -X PUT http://localhost:8000/books/1 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Title",
    "description": "Updated description"
  }'
```

#### Delete Book (Admin Only)
```bash
curl -X DELETE http://localhost:8000/books/1 \
  -H "Authorization: Bearer $TOKEN"
```

---

### 4. Book Copies

#### Get All Copies
```bash
curl http://localhost:8000/copies
```

#### Get Copies of Specific Book
```bash
curl "http://localhost:8000/copies?book_id=1"
```

#### Create Copy (Admin Only)
```bash
curl -X POST http://localhost:8000/copies \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "id_book": 1,
    "inventory_code": "BK0001-01",
    "status": "Available"
  }'
```

---

### 5. Reservations

#### Create Reservation
```bash
curl -X POST http://localhost:8000/reservations \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "id_user": 0,
    "id_copy": 1
  }'
```

Note: `id_user` is automatically set from the token

#### Get My Reservations
```bash
curl http://localhost:8000/reservations \
  -H "Authorization: Bearer $TOKEN"
```

#### Cancel Reservation
```bash
curl -X DELETE http://localhost:8000/reservations/1 \
  -H "Authorization: Bearer $TOKEN"
```

---

### 6. Issues (Admin Only)

#### Get All Issues
```bash
curl http://localhost:8000/issues \
  -H "Authorization: Bearer $TOKEN"
```

#### Issue Book to User
```bash
curl -X POST http://localhost:8000/issues \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "id_user": 2,
    "id_copy": 1
  }'
```

#### Return Book
```bash
curl -X PUT http://localhost:8000/issues/1/return \
  -H "Authorization: Bearer $TOKEN"
```

---

### 7. Fines (Admin Only)

#### Get All Fines
```bash
curl http://localhost:8000/fines \
  -H "Authorization: Bearer $TOKEN"
```

#### Create Fine
```bash
curl -X POST http://localhost:8000/fines \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "id_issue": 1,
    "amount": 5.00
  }'
```

#### Mark Fine as Paid
```bash
curl -X PUT http://localhost:8000/fines/1 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "paid": true
  }'
```

---

## PowerShell Examples (Windows)

For PowerShell, use `Invoke-RestMethod`:

```powershell
# Get books
Invoke-RestMethod -Uri "http://localhost:8000/books" -Method Get

# Login
$body = @{
    email = "admin@library.com"
    password = "admin123"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/auth/login" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body

$TOKEN = $response.access_token

# Get current user
Invoke-RestMethod -Uri "http://localhost:8000/users/me" `
    -Method Get `
    -Headers @{Authorization = "Bearer $TOKEN"}
```

---

## Testing Scenarios

### Scenario 1: Complete User Flow

1. Register new user
2. Login
3. Browse books
4. Reserve a book
5. View reservations
6. Cancel reservation

### Scenario 2: Admin Flow

1. Login as admin
2. Create new book
3. Add 3 copies
4. Issue book to user
5. Create fine for late return
6. Return book
7. Mark fine as paid

### Scenario 3: Search & Filter

1. Search for "Harry Potter"
2. Filter by genre "Fantasy"
3. Filter by year range
4. Get book details
5. Check availability (copies)

---

## Expected HTTP Status Codes

- `200 OK` - Successful GET/PUT
- `201 Created` - Successful POST
- `204 No Content` - Successful DELETE
- `400 Bad Request` - Invalid input
- `401 Unauthorized` - Missing/invalid token
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource not found

---

## API Documentation

Interactive API docs available at:
- http://localhost:8000/docs (Swagger UI)
- http://localhost:8000/redoc (ReDoc)
