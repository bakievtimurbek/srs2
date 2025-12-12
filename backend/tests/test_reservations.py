"""
Tests for reservation endpoints
"""
import pytest


def test_create_reservation(client, user_token, admin_token):
    """Test user can create reservation"""
    # Create book and copy
    book_response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Reserved Book", "author": "Author"}
    )
    book_id = book_response.json()["id_book"]
    
    copy_response = client.post(
        "/copies",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={
            "id_book": book_id,
            "inventory_code": "TEST001",
            "status": "Available"
        }
    )
    copy_id = copy_response.json()["id_copy"]
    
    # Create reservation
    response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"id_copy": copy_id, "id_user": 0}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id_copy"] == copy_id


def test_get_user_reservations(client, user_token, admin_token):
    """Test getting user's reservations"""
    # Create book, copy, and reservation
    book_response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Book", "author": "Author"}
    )
    book_id = book_response.json()["id_book"]
    
    copy_response = client.post(
        "/copies",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"id_book": book_id, "inventory_code": "RES001"}
    )
    copy_id = copy_response.json()["id_copy"]
    
    client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"id_copy": copy_id, "id_user": 0}
    )
    
    # Get reservations
    response = client.get(
        "/reservations",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1


def test_cancel_reservation(client, user_token, admin_token):
    """Test cancelling reservation"""
    # Create reservation
    book_response = client.post(
        "/books",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"title": "Book", "author": "Author"}
    )
    copy_response = client.post(
        "/copies",
        headers={"Authorization": f"Bearer {admin_token}"},
        json={"id_book": book_response.json()["id_book"], "inventory_code": "CAN001"}
    )
    
    res_response = client.post(
        "/reservations",
        headers={"Authorization": f"Bearer {user_token}"},
        json={"id_copy": copy_response.json()["id_copy"], "id_user": 0}
    )
    reservation_id = res_response.json()["id_reservation"]
    
    # Cancel reservation
    response = client.delete(
        f"/reservations/{reservation_id}",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 204
