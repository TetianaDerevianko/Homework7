import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent / "airfryers.db"

SCHEMA = """
DROP TABLE IF EXISTS airfryers;
DROP TABLE IF EXISTS cooking_modes;
DROP TABLE IF EXISTS accessories;
DROP TABLE IF EXISTS airfryer_modes;
DROP TABLE IF EXISTS airfryer_accessories;

-- 1. Довідник моделей аерофритюрниць (10 моделей)
CREATE TABLE airfryers (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    model TEXT NOT NULL UNIQUE,
    capacity_l REAL NOT NULL,
    power_w INTEGER NOT NULL,
    price_uah INTEGER NOT NULL
);

-- 2. Довідник режимів приготування (7 режимів)
CREATE TABLE cooking_modes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    temp_c INTEGER NOT NULL,
    minutes INTEGER NOT NULL,
    is_manual INTEGER NOT NULL DEFAULT 0
);

-- 3. Довідник подарункових аксесуарів (6 позицій, без цін)
CREATE TABLE accessories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

-- 4. Зв'язок: Моделі- Режими приготування
CREATE TABLE airfryer_modes (
    airfryer_id INTEGER NOT NULL REFERENCES airfryers(id),
    mode_id     INTEGER NOT NULL REFERENCES cooking_modes(id),
    PRIMARY KEY (airfryer_id, mode_id)
);


-- 5. Зв'язок: Моделі <-> Подарункові аксесуари в комплекті
CREATE TABLE airfryer_accessories (
    airfryer_id  INTEGER NOT NULL REFERENCES airfryers(id),
    accessory_id INTEGER NOT NULL REFERENCES accessories(id),
    PRIMARY KEY (airfryer_id, accessory_id)
);
"""


# (model, capacity_l, power_w, price_uah)
AIRFRYERS = [
    ("Tefal Easy Fry", 4.2, 1500, 3990),
    ("Philips Airfryer XL", 6.2, 2000, 5990),
    ("Bosch Series 6", 7.2, 1800, 6490),
    ("Cosori Dual Blaze", 6.4, 1750, 6990),
    ("Ninja Foodi Max", 9.5, 2470, 8990),
    ("Xiaomi Smart Air Fryer", 6.5, 1800, 4290),
    ("Gorenje AF1409DW", 3.5, 1450, 2890),
    ("Electrolux Explore 6", 5.4, 1800, 5290),
    ("Moulinex Easy Fry Grill", 4.2, 1400, 4490),
    ("Cecotec Cecofry Bombastik", 6.0, 1700, 3790),
]

# (name, temp_c, minutes, is_manual)
COOKING_MODES = [
    ("Картопля фрі", 200, 22, 0),
    ("Куриця", 185, 18, 0),
    ("Піца", 190, 10, 0),
    ("Овочі", 180, 15, 0),
    ("Риба", 180, 12, 0),
    ("Випічка", 170, 20, 0),
    ("Ручне налаштування", 180, 15, 1),
]

# (name,) без цін, бо йдуть як безкоштовні бонуси в комплекті
ACCESSORIES = [
    ("Силіконова форма багаторазова",),
    ("Пергаментні вкладки (100 шт.)",),
    ("Форма для випічки антипригарна",),
    ("Решітка для шашлику зі шпажками",),
    ("Щипці кухонні силіконові",),
    ("Розпилювач для олії",),
]

# У деяких моделей відсутні частина режимів
AIRFRYER_MODES = [
    # Tefal Easy Fry (id=1): без Піци, Випічки та Ручного налаштування
    (1, 1), (1, 2), (1, 4), (1, 5),
    # Philips Airfryer XL (id=2): без Піци та Риби
    (2, 1), (2, 2), (2, 4), (2, 6), (2, 7),
    # Bosch Series 6 (id=3): без Риби
    (3, 1), (3, 2), (3, 3), (3, 4), (3, 6), (3, 7),
    # Cosori Dual Blaze (id=4): усі 7 режимів
    (4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (4, 7),
    # Ninja Foodi Max (id=5): усі 7 режимів (універсальна двозонна модель)
    (5, 1), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7),
    # Xiaomi Smart Air Fryer (id=6): без Піци
    (6, 1), (6, 2), (6, 4), (6, 5), (6, 6), (6, 7),
    # Gorenje AF1409DW (id=7): базова модель — Картопля фрі, Куриця, Овочі, Ручне налаштування
    (7, 1), (7, 2), (7, 4), (7, 7),
    # Electrolux Explore 6 (id=8): без Риби та Випічки
    (8, 1), (8, 2), (8, 3), (8, 4), (8, 7),
    # Moulinex Easy Fry Grill (id=9): без Піци та Риби
    (9, 1), (9, 2), (9, 4), (9, 6), (9, 7),
    # Cecotec Cecofry Bombastik (id=10): без Риби
    (10, 1), (10, 2), (10, 3), (10, 4), (10, 6), (10, 7),
]

#Подарункові аксесуари в комплекті при продажу
AIRFRYER_ACCESSORIES = [
    (1, 2),
    (2, 2), (2, 5),
    (3, 3), (3, 4), (3, 5),
    (4, 1), (4, 3), (4, 4), (4, 6),
    # Ninja Foodi Max (id=5)
    (5, 2), (5, 4), (5, 6),
    # Xiaomi Smart Air Fryer (id=6)
    (6, 1), (6, 3),
    # Gorenje AF1409DW (id=7)
    (7, 2),
    # Electrolux Explore 6 (id=8)
    (8, 2), (8, 5),
    # Moulinex Easy Fry Grill (id=9)
    (9, 4), (9, 6),
    # Cecotec Cecofry Bombastik (id=10)
    (10, 1), (10, 3), (10, 6),
]

TABLES = (
    "airfryers",
    "cooking_modes",
    "accessories",
    "airfryer_modes",
    "airfryer_accessories",
)


def main():
    with sqlite3.connect(DB_FILE) as conn:
        conn.executescript(SCHEMA)
        conn.executemany(
            "INSERT INTO airfryers (model, capacity_l, power_w, price_uah) VALUES (?, ?, ?, ?)",
            AIRFRYERS,
        )
        conn.executemany(
            "INSERT INTO cooking_modes (name, temp_c, minutes, is_manual) VALUES (?, ?, ?, ?)",
            COOKING_MODES,
        )
        conn.executemany(
            "INSERT INTO accessories (name) VALUES (?)",
            ACCESSORIES,
        )
        conn.executemany(
            "INSERT INTO airfryer_modes (airfryer_id, mode_id) VALUES (?, ?)",
            AIRFRYER_MODES,
        )
        conn.executemany(
            "INSERT INTO airfryer_accessories (airfryer_id, accessory_id) VALUES (?, ?)",
            AIRFRYER_ACCESSORIES,
        )

    print("Готово:", DB_FILE.name)
    with sqlite3.connect(DB_FILE) as conn:
        for table in TABLES:
            n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            print(f"  {table}: {n} рядків")
    conn.close()

if __name__ == "__main__":
    main()

    