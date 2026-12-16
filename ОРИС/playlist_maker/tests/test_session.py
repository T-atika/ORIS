import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir)))

import playlist_maker


def test_session_empty_for_guest(client):
    with client.session_transaction() as session:
        assert "user_id" not in session


def test_session_after_login_user1(client):
    client.post("/login", data={"username": "user1", "password": "TestPassword123"})
    with client.session_transaction() as session:
        assert "user_id" in session
        assert session["user_id"] == 1


def test_session_after_login_user2(client):
    client.post("/login", data={"username": "user2", "password": "TestPassword123"})
    with client.session_transaction() as session:
        assert session["user_id"] == 2


def test_session_after_logout(client):
    client.post("/login", data={"username": "user1", "password": "TestPassword123"})
    with client.session_transaction() as session:
        assert "user_id" in session
    client.get("/logout")
    with client.session_transaction() as session:
        assert "user_id" not in session


def test_session_invalid_login_does_not_set_user_id(client):
    client.post("/login", data={"username": "user1", "password": "wrong"})
    with client.session_transaction() as session:
        assert "user_id" not in session


def test_guest_sees_empty_playlist_list(client):
    response = client.get("/")
    html = response.get_data(as_text=True)
    assert "Chill Vibes" not in html
    assert "Workout Energy" not in html


def test_user2_sees_only_own_playlists(client):
    client.post("/login", data={"username": "user2", "password": "TestPassword123"})
    response = client.get("/")
    html = response.get_data(as_text=True)
    assert "Chill Vibes" not in html
    assert "Workout Energy" not in html
    assert "Evening Jazz" not in html


def test_session_persists_across_requests(client):
    client.post("/login", data={"username": "user1", "password": "TestPassword123"})
    client.get("/")
    client.get("/playlists/1")
    with client.session_transaction() as session:
        assert session["user_id"] == 1