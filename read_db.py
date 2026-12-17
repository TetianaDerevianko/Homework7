# read_db.py — читаємо базу airfryers.db з Python через pandas.
# Запуск:  python read_db.py   (airfryers.db має лежати поруч; якщо немає — python make_db.py)
# Потрібно лише pandas: sqlite3 вже вбудований у Python.

import sqlite3
from pathlib import Path

import pandas as pd

DB_FILE = Path(__file__).resolve().parent / "airfryers.db"

# 1. Підключаємося до бази (це просто файл)
conn = sqlite3.connect(DB_FILE)
conn.execute("PRAGMA foreign_keys = ON")

# 2. Уся таблиця → DataFrame
airfryers = pd.read_sql_query("SELECT * FROM airfryers", conn)
print(airfryers)
print()

# 3.JOIN + GROUP BY: скільки режимів і подарункових аксесуарів у кожної моделі
summary_query = """
SELECT a.model,
       a.price_uah,
       COUNT(DISTINCT am.mode_id) AS modes_count,
       COUNT(DISTINCT aa.accessory_id) AS gifts_count
FROM airfryers AS a
LEFT JOIN airfryer_modes AS am ON a.id = am.airfryer_id
LEFT JOIN airfryer_accessories AS aa ON a.id = aa.airfryer_id
GROUP BY a.id
ORDER BY a.price_uah
"""
summary = pd.read_sql_query(summary_query, conn)
print(summary)
print()

# 4. JOIN + фільтр за назвою режиму (запит: які моделі готують "Піцу")
mode_query = """
SELECT a.model,
       a.price_uah,
       cm.name AS mode_name,
       cm.temp_c,
       cm.minutes
FROM airfryers AS a
JOIN airfryer_modes AS am ON a.id = am.airfryer_id
JOIN cooking_modes AS cm ON cm.id = am.mode_id
WHERE cm.name = ?
ORDER BY a.price_uah
"""
pizza_models = pd.read_sql_query(mode_query, conn, params=("Піца",))
print(pizza_models)
print()

# 6. Закриваємо з'єднання
conn.close()
