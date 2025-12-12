"""
Seed script to populate the database with sample data
Run with: python -m app.seed_data
"""
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models.user import User, UserRole
from app.models.book import Book
from app.models.book_copy import BookCopy, CopyStatus
from app.security.password import get_password_hash


def seed_users(db: Session):
    """Create sample users"""
    users = [
        User(
            email="admin@library.com",
            name="Admin User",
            phone="+1234567890",
            password=get_password_hash("admin123"),
            role=UserRole.ADMIN
        ),
        User(
            email="user@library.com",
            name="John Doe",
            phone="+0987654321",
            password=get_password_hash("user123"),
            role=UserRole.USER
        ),
        User(
            email="jane@library.com",
            name="Jane Smith",
            phone="+1122334455",
            password=get_password_hash("user123"),
            role=UserRole.USER
        ),
    ]
    
    for user in users:
        existing = db.query(User).filter(User.email == user.email).first()
        if not existing:
            db.add(user)
    
    db.commit()
    print("✅ Users seeded")


def seed_books(db: Session):
    """Create sample books"""
    books_data = [
        {
            "title": "1984",
            "author": "George Orwell",
            "year": 1949,
            "genre": "Dystopian",
            "isbn": "978-0451524935",
            "description": "A dystopian social science fiction novel and cautionary tale.",
            "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400&h=600&fit=crop"
        },
        {
            "title": "To Kill a Mockingbird",
            "author": "Harper Lee",
            "year": 1960,
            "genre": "Fiction",
            "isbn": "978-0061120084",
            "description": "A novel about the serious issues of rape and racial inequality.",
            "image_url": "https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400&h=600&fit=crop"
        },
        {
            "title": "The Great Gatsby",
            "author": "F. Scott Fitzgerald",
            "year": 1925,
            "genre": "Classic",
            "isbn": "978-0743273565",
            "description": "A story of the fabulously wealthy Jay Gatsby and his love for Daisy Buchanan.",
            "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400&h=600&fit=crop"
        },
        {
            "title": "Pride and Prejudice",
            "author": "Jane Austen",
            "year": 1813,
            "genre": "Romance",
            "isbn": "978-0141439518",
            "description": "A romantic novel of manners.",
            "image_url": "https://images.unsplash.com/photo-1509021436665-8f07dbf5bf1d?w=400&h=600&fit=crop"
        },
        {
            "title": "The Catcher in the Rye",
            "author": "J.D. Salinger",
            "year": 1951,
            "genre": "Fiction",
            "isbn": "978-0316769488",
            "description": "A story about teenage rebellion and alienation.",
            "image_url": "https://images.unsplash.com/photo-1589998059171-988d887df646?w=400&h=600&fit=crop"
        },
        {
            "title": "Harry Potter and the Sorcerer's Stone",
            "author": "J.K. Rowling",
            "year": 1997,
            "genre": "Fantasy",
            "isbn": "978-0439708180",
            "description": "The first novel in the Harry Potter series.",
            "image_url": "https://images.unsplash.com/photo-1621351183012-e2f9972dd9bf?w=400&h=600&fit=crop"
        },
        {
            "title": "The Hobbit",
            "author": "J.R.R. Tolkien",
            "year": 1937,
            "genre": "Fantasy",
            "isbn": "978-0547928227",
            "description": "A fantasy novel about the adventures of hobbit Bilbo Baggins.",
            "image_url": "https://images.unsplash.com/photo-1621944190310-e3cca1564bd7?w=400&h=600&fit=crop"
        },
        {
            "title": "Fahrenheit 451",
            "author": "Ray Bradbury",
            "year": 1953,
            "genre": "Science Fiction",
            "isbn": "978-1451673319",
            "description": "A dystopian novel about a future where books are banned.",
            "image_url": "https://images.unsplash.com/photo-1610297858607-2a2e8ab89c49?w=400&h=600&fit=crop"
        },
        {
            "title": "The Lord of the Rings",
            "author": "J.R.R. Tolkien",
            "year": 1954,
            "genre": "Fantasy",
            "isbn": "978-0544003415",
            "description": "An epic high-fantasy novel.",
            "image_url": "https://images.unsplash.com/photo-1618519764620-7403abdbdfe9?w=400&h=600&fit=crop"
        },
        {
            "title": "Animal Farm",
            "author": "George Orwell",
            "year": 1945,
            "genre": "Political Satire",
            "isbn": "978-0451526342",
            "description": "An allegorical novella about Stalinism.",
            "image_url": "https://images.unsplash.com/photo-1592496431122-2349e0fbc666?w=400&h=600&fit=crop"
        },
        {
            "title": "Brave New World",
            "author": "Aldous Huxley",
            "year": 1932,
            "genre": "Science Fiction",
            "isbn": "978-0060850524",
            "description": "A dystopian novel set in a futuristic World State.",
            "image_url": "https://images.unsplash.com/photo-1524578271613-d550eacf6090?w=400&h=600&fit=crop"
        },
        {
            "title": "The Chronicles of Narnia",
            "author": "C.S. Lewis",
            "year": 1950,
            "genre": "Fantasy",
            "isbn": "978-0066238500",
            "description": "A series of fantasy novels for children.",
            "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400&h=600&fit=crop"
        },
        {
            "title": "Moby-Dick",
            "author": "Herman Melville",
            "year": 1851,
            "genre": "Adventure",
            "isbn": "978-1503280786",
            "description": "The narrative of Captain Ahab's obsessive quest.",
            "image_url": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400&h=600&fit=crop"
        },
        {
            "title": "War and Peace",
            "author": "Leo Tolstoy",
            "year": 1869,
            "genre": "Historical Fiction",
            "isbn": "978-1400079988",
            "description": "A novel that intertwines the lives of families during Napoleon's invasion.",
            "image_url": "https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400&h=600&fit=crop"
        },
        {
            "title": "The Odyssey",
            "author": "Homer",
            "year": -700,
            "genre": "Epic",
            "isbn": "978-0140268867",
            "description": "An ancient Greek epic poem.",
            "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400&h=600&fit=crop"
        },
    ]
    
    for book_data in books_data:
        existing = db.query(Book).filter(Book.isbn == book_data["isbn"]).first()
        if not existing:
            book = Book(**book_data)
            db.add(book)
    
    db.commit()
    print("✅ Books seeded")


def seed_copies(db: Session):
    """Create book copies for each book"""
    books = db.query(Book).all()
    
    for i, book in enumerate(books):
        # Create 2-3 copies per book
        num_copies = 2 if i % 2 == 0 else 3
        
        for j in range(num_copies):
            inventory_code = f"BK{book.id_book:04d}-{j+1:02d}"
            existing = db.query(BookCopy).filter(
                BookCopy.inventory_code == inventory_code
            ).first()
            
            if not existing:
                copy = BookCopy(
                    id_book=book.id_book,
                    inventory_code=inventory_code,
                    status=CopyStatus.AVAILABLE
                )
                db.add(copy)
    
    db.commit()
    print("✅ Book copies seeded")


def main():
    """Main seeding function"""
    print("🌱 Starting database seeding...")
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        seed_users(db)
        seed_books(db)
        seed_copies(db)
        print("✅ Database seeded successfully!")
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()
