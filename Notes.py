"""Менеджер нотаток: додавання, перегляд, пошук, редагування, видалення."""
import json
import logging
from datetime import datetime
from pathlib import Path

# Файли зберігаються поруч із програмою
BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "notes.json"
LOG_FILE = BASE_DIR / "app.log"

logging.basicConfig(filename=LOG_FILE, level=logging.INFO, encoding="utf-8",
                    format="%(asctime)s %(levelname)s %(message)s")


def load_notes():
    """Читає нотатки з файлу; якщо файлу ще немає, повертає порожній список."""
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_notes(notes):
    """Записує всі нотатки у JSON-файл."""
    text = json.dumps(notes, ensure_ascii=False, indent=2)
    DATA_FILE.write_text(text, encoding="utf-8")


def add_note(notes):
    """Запитує дані нової нотатки та зберігає її."""
    title = input("Назва: ").strip()
    if not title:
        print("Назва не може бути порожньою.")
        return
    text = input("Текст: ").strip()
    category = input("Категорія: ").strip() or "Без категорії"
    tags = [t.strip() for t in input("Теги (через кому): ").split(",") if t.strip()]
    note = {
        "id": max((n["id"] for n in notes), default=0) + 1,
        "title": title,
        "text": text,
        "category": category,
        "tags": tags,
        "created": datetime.now().strftime("%d.%m.%Y %H:%M"),
    }
    notes.append(note)
    save_notes(notes)
    logging.info("Додано нотатку %s", note["id"])
    print("Нотатку збережено.")


def show_notes(notes):
    """Виводить список нотаток."""
    if not notes:
        print("Нотаток ще немає.")
        return
    for n in notes:
        print(f"\n[{n['id']}] {n['title']} ({n['category']}), {n['created']}")
        print(n["text"])
        if n["tags"]:
            print("Теги:", ", ".join(n["tags"]))


def find_by_id(notes):
    """Запитує номер і повертає нотатку або None."""
    raw = input("Номер нотатки: ").strip()
    for n in notes:
        if str(n["id"]) == raw:
            return n
    print("Нотатку не знайдено.")
    return None


def search_notes(notes):
    """Шукає за назвою, текстом, категорією або тегом."""
    query = input("Що шукати: ").strip().lower()
    found = [n for n in notes
             if query in " ".join([n["title"], n["text"], n["category"], *n["tags"]]).lower()]
    show_notes(found) if found else print("Нічого не знайдено.")


def edit_note(notes):
    """Змінює поля нотатки; порожнє введення залишає старе значення."""
    note = find_by_id(notes)
    if note is None:
        return
    for key, label in (("title", "Назва"), ("text", "Текст"), ("category", "Категорія")):
        note[key] = input(f"{label} [{note[key]}]: ").strip() or note[key]
    tags = input(f"Теги [{', '.join(note['tags'])}]: ").strip()
    if tags:
        note["tags"] = [t.strip() for t in tags.split(",") if t.strip()]
    save_notes(notes)
    logging.info("Змінено нотатку %s", note["id"])
    print("Зміни збережено.")


def delete_note(notes):
    """Видаляє нотатку після підтвердження."""
    note = find_by_id(notes)
    if note is None or input("Видалити? (так/ні): ").strip().lower() != "так":
        return
    notes.remove(note)
    save_notes(notes)
    logging.info("Видалено нотатку %s", note["id"])
    print("Нотатку видалено.")


def main():
    """Головне меню програми."""
    notes = load_notes()
    logging.info("Програму запущено")
    while True:
        print("\n1. Додати нотатку\n2. Показати всі\n3. Пошук\n4. Редагувати\n5. Видалити\n0. Вихід")
        choice = input("Ваш вибір: ").strip()
        if choice == "1":
            add_note(notes)
        elif choice == "2":
            show_notes(notes)
        elif choice == "3":
            search_notes(notes)
        elif choice == "4":
            edit_note(notes)
        elif choice == "5":
            delete_note(notes)
        elif choice == "0":
            logging.info("Програму завершено")
            break
        else:
            print("Невідома команда.")


if __name__ == "__main__":
    main()
