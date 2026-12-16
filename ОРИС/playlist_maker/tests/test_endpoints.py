import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir)))

import playlist_maker


def test_homepage_success(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Мои плейлисты" in response.get_data(as_text=True)


def test_get_missing_playlist(client):
    client.post("/login", data={"username": "user1", "password": "TestPassword123"})

    response = client.get("/playlists/9999")
    assert response.status_code == 404


def test_login_success(client):
    response = client.post("/login", data={"username": "user1", "password": "TestPassword123"})
    assert response.status_code == 302
    assert response.headers["Location"] == "/"


def test_login_fail(client):
    response = client.post("/login", data={"username": "user1", "password": "wrong_password"})
    assert response.status_code == 200
    assert "Неверный логин или пароль" in response.get_data(as_text=True)


def test_protected_route_unauthorized(client):
    response = client.get("/playlists/add")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_create_playlist_success(client, db):
    client.post("/login", data={"username": "user1", "password": "TestPassword123"})

    response = client.post("/playlists/add", data={
        "title": "New Test Playlist",
        "genre": "Pop",
        "description": "Test description",
        "created_at": "2024-05-01"
    }, follow_redirects=True)

    assert response.status_code == 200

    playlist = db.execute(
        "SELECT * FROM playlists WHERE title = ? AND user_id = 1",
        ("New Test Playlist",)
    ).fetchone()
    assert playlist is not None
    assert playlist["genre"] == "Pop"


def test_create_playlist_invalid_data(client):
    client.post("/login", data={"username": "user1", "password": "TestPassword123"})

    response = client.post("/playlists/add", data={
        "title": "",
        "genre": "Pop",
        "created_at": "2024-05-01"
    })

    assert response.status_code == 200
    assert "Название плейлиста обязательно" in response.get_data(as_text=True)


def test_access_rights_user2_cannot_edit_user1(client):
    client.post("/login", data={"username": "user2", "password": "TestPassword123"})

    response = client.get("/playlists/1/edit")

    assert response.status_code == 404