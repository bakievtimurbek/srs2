from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, users, books, copies, issues, reservations, fines

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management System",
    description="A modern library management system with user authentication and book tracking",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(books.router)
app.include_router(copies.router)
app.include_router(issues.router)
app.include_router(reservations.router)
app.include_router(fines.router)


@app.get("/")
def root():
    return {
        "message": "Library Management System API",
        "docs": "/docs",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
