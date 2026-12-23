"""Менеджер нотаток: частина 1 (додавання та перегляд)."""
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


def main():
    """Головне меню програми."""
    notes = load_notes()
    logging.info("Програму запущено")
    while True:
        print("\n1. Додати нотатку\n2. Показати всі\n0. Вихід")
        choice = input("Ваш вибір: ").strip()
        if choice == "1":
            add_note(notes)
        elif choice == "2":
            show_notes(notes)
        elif choice == "0":
            logging.info("Програму завершено")
            break
        else:
            print("Невідома команда.")


if __name__ == "__main__":
    main()
