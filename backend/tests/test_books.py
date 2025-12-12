"""
Tests for book endpoints
"""
import pytest


def test_create_book_admin(client, admin_token):
    """Test admin can create book"""
    response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={
            "title": "Test Book",
            "author": "Test Author",
            "year": 2024,
            "genre": "Fiction",
            "isbn": "978-1234567890",
            "description": "A test book",
            "is_offline": False
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Book"
    assert data["author"] == "Test Author"
    assert "id_book" in data


def test_create_book_user_forbidden(client, user_token):
    """Test regular user cannot create book"""
    response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {user_token}"},
        json={
            "title": "Test Book",
            "author": "Test Author"
        }
    )
    assert response.status_code == 403


def test_get_books(client, admin_token):
    """Test getting all books"""
    # Create some books
    for i in range(3):
        client.post(
            "/books",
            headers={"Authorization": f"Bearer {admin_token}"},
            json={
                "title": f"Book {i}",
                "author": f"Author {i}",
                "genre": "Fiction"
            }
        )
    
    # Get all books
    response = client.get("/books")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 3


def test_get_book_by_id(client, admin_token):
    """Test getting specific book by ID"""
    # Create book
    create_response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={
            "title": "Specific Book",
            "author": "Specific Author"
        }
    )
    book_id = create_response.json()["id_book"]
    
    # Get book
    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Specific Book"


def test_search_books(client, admin_token):
    """Test searching books by title/author"""
    # Create books
    client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Harry Potter", "author": "J.K. Rowling"}
    )
    client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Lord of the Rings", "author": "Tolkien"}
    )
    
    # Search for "Harry"
    response = client.get("/books?search=Harry")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert any("Harry" in book["title"] for book in data)


def test_filter_books_by_genre(client, admin_token):
    """Test filtering books by genre"""
    # Create books with different genres
    client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Fantasy Book", "author": "Author", "genre": "Fantasy"}
    )
    client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "SciFi Book", "author": "Author", "genre": "Science Fiction"}
    )
    
    # Filter by Fantasy
    response = client.get("/books?genre=Fantasy")
    assert response.status_code == 200
    data = response.json()
    assert all(book["genre"] == "Fantasy" for book in data if book.get("genre"))


def test_update_book(client, admin_token):
    """Test updating book"""
    # Create book
    create_response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Original Title", "author": "Author"}
    )
    book_id = create_response.json()["id_book"]
    
    # Update book
    response = client.put(
        f"/books/{book_id}",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Updated Title"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"


def test_delete_book(client, admin_token):
    """Test deleting book"""
    # Create book
    create_response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "To Delete", "author": "Author"}
    )
    book_id = create_response.json()["id_book"]
    
    # Delete book
    response = client.delete(
        f"/books/{book_id}",
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 204
    
    # Verify deleted
    get_response = client.get(f"/books/{book_id}")
    assert get_response.status_code == 404
