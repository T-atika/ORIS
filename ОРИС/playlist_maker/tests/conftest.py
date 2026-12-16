import os
import sys
import sqlite3
import pytest
from werkzeug.security import generate_password_hash

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import playlist_maker


@pytest.fixture(scope="session")
def password_hash():
    return generate_password_hash("TestPassword123")


@pytest.fixture
def app(tmp_path, password_hash):
    test_db_path = tmp_path / "test_playlist.db"
    playlist_maker.DATABASE = str(test_db_path)

    playlist_maker.app.config["TESTING"] = True

    db = sqlite3.connect(str(test_db_path))
    cursor = db.cursor()

    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE playlists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT NOT NULL,
            description TEXT,
            track_count INTEGER DEFAULT 0,
            created_at TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

    cursor.execute('''
        CREATE TABLE tracks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            artist TEXT NOT NULL,
            playlist_id INTEGER NOT NULL,
            FOREIGN KEY (playlist_id) REFERENCES playlists(id)
        )
    ''')

    cursor.executemany(
        "INSERT INTO users (id, username, password_hash) VALUES (?, ?, ?)",
        [
            (1, "user1", password_hash),
            (2, "user2", password_hash),
        ]
    )

    cursor.executemany(
        "INSERT INTO playlists (id, title, genre, description, track_count, created_at, user_id) VALUES (?, ?, ?, ?, ?, ?, ?)",
        [
            (1, "Chill Vibes", "Lo-Fi", "Спокойная музыка", 2, "2025-07-15", 1),
            (2, "Workout Energy", "Rock", "Рок", 2, "2024-02-20", 1),
            (3, "Evening Jazz", "Jazz", "Классический джаз", 2, "2026-06-06", 1),
        ]
    )

    cursor.executemany(
        "INSERT INTO tracks (title, artist, playlist_id) VALUES (?, ?, ?)",
        [
            ("Midnight City", "M83", 1),
            ("Intro", "The xx", 1),
            ("Thunderstruck", "AC/DC", 2),
            ("Back in Black", "AC/DC", 2),
            ("Take Five", "Dave Brubeck", 3),
            ("So What", "Miles Davis", 3),
        ]
    )

    db.commit()
    db.close()

    yield playlist_maker.app

    if test_db_path.exists():
        test_db_path.unlink()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def db(app):
    connection = sqlite3.connect(app.config.get("DATABASE", playlist_maker.DATABASE))
    connection.row_factory = sqlite3.Row
    yield connection
    connection.close()