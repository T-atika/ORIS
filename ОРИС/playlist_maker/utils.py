def validate_title(title):
    if not title or not title.strip():
        return "Название плейлиста обязательно"
    if len(title.strip()) > 100:
        return "Название слишком длинное (максимум 100 символов)"
    return None


def validate_genre(genre):
    if not genre or not genre.strip():
        return "Жанр обязателен"
    return None


def validate_created_at(created_at):
    if not created_at or not created_at.strip():
        return "Дата создания обязательна"

    date_str = created_at.strip()
    parts = date_str.split("-")

    if len(parts) != 3:
        return "Неверный формат даты (ожидается YYYY-MM-DD)"

    for part in parts:
        if not part.isdigit():
            return "Неверный формат даты (ожидается YYYY-MM-DD)"

    year, month, day = int(parts[0]), int(parts[1]), int(parts[2])

    if not (1 <= month <= 12 and 1 <= day <= 31 and year > 0):
        return "Некорректная дата"

    return None


def validate_password(password):
    if not password:
        return "Пароль обязателен"
    if len(password) < 6:
        return "Пароль должен содержать минимум 6 символов"
    if len(password) > 128:
        return "Пароль слишком длинный"
    return None


def validate_passwords_match(password, password_confirm):
    if password != password_confirm:
        return "Пароли не совпадают"
    return None


def sanitize_string(text):
    if not text:
        return ""
    return text.strip()