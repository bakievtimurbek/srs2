# 🚀 Quick Start Guide - Library Management System

## Prerequisites

- **Docker** and **Docker Compose** installed
- OR **Node.js 18+** and **Python 3.11+**

---

## Method 1: Docker (Recommended) ⭐

### 1. Navigate to project directory
```bash
cd C:\Users\faruh\Desktop\srs2
```

### 2. Start all services
```bash
docker-compose up -d
```

This command will:
- Create PostgreSQL database
- Start backend FastAPI server
- Start frontend React dev server
- Initialize pgAdmin
- Seed database with sample data

### 3. Wait for initialization (~30-60 seconds)

Watch the logs:
```bash
docker-compose logs -f backend
```

Wait until you see: "✅ Database seeded successfully!"

### 4. Access the application

- **Frontend**: http://localhost:5173
- **Backend API Docs**: http://localhost:8000/docs
- **pgAdmin**: http://localhost:5050

### 5. Login with demo credentials

**Admin Account:**
- Email: `admin@library.com`
- Password: `admin123`

**Regular User:**
- Email: `user@library.com`
- Password: `user123`

### 6. Stop the application
```bash
docker-compose down
```

---

## Method 2: Manual Setup

### Backend

```bash
# Navigate to backend
cd C:\Users\faruh\Desktop\srs2\backend

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Seed database
python -m app.seed_data

# Run server
uvicorn app.main:app --reload
```

Backend will run on http://localhost:8000

### Frontend

Open a NEW terminal:

```bash
# Navigate to frontend
cd C:\Users\faruh\Desktop\srs2\frontend

# Install dependencies
npm install

# Run dev server
npm run dev
```

Frontend will run on http://localhost:5173

### Database

Make sure PostgreSQL is installed and running with these credentials:
- User: `library_user`
- Password: `library_pass`
- Database: `library_db`
- Port: `5432`

---

## 🎯 What to Try

### Browse Books
1. Go to http://localhost:5173
2. Click "Catalog" in the navigation
3. Try searching for "Harry Potter"
4. Filter by genre "Fantasy"

### Reserve a Book
1. Click on any book card
2. View the book details
3. Click "Reserve Book"
4. Login if prompted
5. Check your Dashboard

### User Dashboard
1. Click "Dashboard" in navigation
2. View your active reservations
3. Try canceling a reservation

### Admin Features
1. Login as admin (admin@library.com / admin123)
2. Access http://localhost:8000/docs
3. Try the API endpoints directly

---

## 📊 Database Access

### pgAdmin
1. Open http://localhost:5050
2. Login:
   - Email: `admin@library.com`
   - Password: `admin`
3. Add new server:
   - Name: Library DB
   - Host: `postgres` (or `localhost` if running manually)
   - Port: `5432`
   - Username: `library_user`
   - Password: `library_pass`

---

## 🔧 Troubleshooting

### Port already in use
If ports 5432, 5050, 5173, or 8000 are in use:

```bash
# Stop all containers
docker-compose down

# Check what's using the port (example for 5432)
netstat -ano | findstr :5432

# Kill the process or change ports in docker-compose.yml
```

### Database connection error
```bash
# Restart just the database
docker-compose restart postgres

# Check database is healthy
docker-compose ps
```

### Frontend not loading
```bash
# Rebuild frontend container
docker-compose up -d --build frontend

# Check logs
docker-compose logs frontend
```

### Clear everything and restart
```bash
# Stop and remove all containers, networks, volumes
docker-compose down -v

# Rebuild and start fresh
docker-compose up -d --build
```

---

## 📝 Sample Books Included

The database is pre-loaded with 15 books:
- 1984 (George Orwell)
- To Kill a Mockingbird (Harper Lee)
- The Great Gatsby (F. Scott Fitzgerald)
- Harry Potter and the Sorcerer's Stone (J.K. Rowling)
- The Hobbit (J.R.R. Tolkien)
- And 10 more classics!

Each book has 2-3 copies available.

---

## 🎨 Features to Explore

✅ **Hero Slider** - Auto-playing carousel on home page  
✅ **Book Cards** - Hover to see lift effect  
✅ **Search & Filter** - Find books by title, author, genre, year  
✅ **Responsive Design** - Resize window to see mobile layout  
✅ **Animations** - Smooth transitions and effects  
✅ **Modals** - Interactive dialogs for confirmations  
✅ **Dashboard** - Track your reservations  

---

## 🚀 Next Steps

1. **Start the application** using Docker
2. **Browse the catalog** and explore books
3. **Create an account** or use demo credentials
4. **Reserve some books** and check your dashboard
5. **Explore the API docs** at /docs
6. **Check pgAdmin** to see the database structure

---

**Need help?** Check the main [README.md](file:///c:/Users/faruh/Desktop/srs2/README.md) for more details!

**Enjoy your Library Management System! 📚**
