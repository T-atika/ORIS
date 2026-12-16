import pytest
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
sys.path.insert(0, project_root)

from utils import (
    validate_title,
    validate_genre,
    validate_created_at,
    validate_password,
    validate_passwords_match,
    sanitize_string,
)


@pytest.mark.parametrize('title', [
    "Chill Vibes",
    "  Jazz Collection  ",
    "A" * 100,
])
def test_validate_title_success(title):
    assert validate_title(title) is None


@pytest.mark.parametrize('title, expected_error', [
    ("", "Название плейлиста обязательно"),
    ("   ", "Название плейлиста обязательно"),
    ("A" * 101, "Название слишком длинное (максимум 100 символов)"),
])
def test_validate_title_fail(title, expected_error):
    assert validate_title(title) == expected_error


@pytest.mark.parametrize('genre', [
    "Rock",
    "Lo-Fi",
    "Jazz",
])
def test_validate_genre_success(genre):
    assert validate_genre(genre) is None


@pytest.mark.parametrize('genre, expected_error', [
    ("", "Жанр обязателен"),
    ("  ", "Жанр обязателен"),
])
def test_validate_genre_fail(genre, expected_error):
    assert validate_genre(genre) == expected_error


@pytest.mark.parametrize('date_str', [
    "2024-01-15",
    "2024-12-31",
    "2024-01-01",
])
def test_validate_created_at_success(date_str):
    assert validate_created_at(date_str) is None


@pytest.mark.parametrize('date_str, expected_error', [
    ("", "Дата создания обязательна"),
    ("2024/01/15", "Неверный формат даты (ожидается YYYY-MM-DD)"),
    ("not-a-date", "Неверный формат даты (ожидается YYYY-MM-DD)"),
    ("2024-13-01", "Некорректная дата"),
    ("2024-00-15", "Некорректная дата"),
])
def test_validate_created_at_fail(date_str, expected_error):
    assert validate_created_at(date_str) == expected_error


@pytest.mark.parametrize('password', [
    "TestPassword123",
    "123456",
    "a" * 128,
])
def test_validate_password_success(password):
    assert validate_password(password) is None


@pytest.mark.parametrize('password, expected_error', [
    ("", "Пароль обязателен"),
    ("12345", "Пароль должен содержать минимум 6 символов"),
    ("A" * 129, "Пароль слишком длинный"),
])
def test_validate_password_fail(password, expected_error):
    assert validate_password(password) == expected_error


def test_passwords_match_success():
    assert validate_passwords_match("Test123", "Test123") is None


def test_passwords_match_fail():
    assert validate_passwords_match("Test123", "Test456") == "Пароли не совпадают"


@pytest.mark.parametrize('text, expected', [
    ("  hello  ", "hello"),
    ("hello", "hello"),
    ("", ""),
    (None, ""),
    ("   ", ""),
])
def test_sanitize_string_success(text, expected):
    assert sanitize_string(text) == expected