--База: airfryers.db

-- ===== C1. Три SELECT з WHERE, ORDER BY або LIMIT =====
--- ===== C1. Три SELECT з WHERE, ORDER BY або LIMIT =====
-- 1) Усі моделі аерогрилів, відсортовані від найдешевших до найдорожчих
---   Результат: 10 моделей аерофритюрниць,з усіма колонками , відсортовані за зростанням цін
SELECT *
FROM airfryers
ORDER BY price_uah;

-- 2) Питання: Які автоматичні режими (is_manual = 0) 
-- мають температуру 180°C і більше, відсортовані за часом приготування від найшвидшого?
-- Результат:5 автоматичних режимів (Піца, Риба, Овочі, Куриця, Картопля фрі) з назвами, температурою та часом, відсортовані 
-- від найшвидшого
SELECT name, temp_c, minutes
FROM cooking_modes
WHERE is_manual = 0 AND temp_c >= 180
ORDER BY minutes ASC;

-- 3) Питання: Які 2 найдорожчі моделі аерофритюрниць у каталозі?
--    Результат: Результат: Ninja Foodi Max 8990; Cosori Dual Blaze	6990
SELECT model, price_uah
FROM airfryers
ORDER BY price_uah DESC
LIMIT 2;

-- ===== C2. Два JOIN =====

-- 4) INNER JOIN. Питання: Які моделі підтримують режим "Піца" та відсортувати за зростанням ціни?
-- Результат: 5 моделей: Cecotec Cecofry Bombastik, Electrolux Explore 6, Bosch Series 6, Cosori Dual Blaze, Ninja Foodi Max,
-- відсортовані від найдешевших до найдорожчих
SELECT a.model,
       a.price_uah,
       cm.name AS mode_name,
       cm.temp_c,
       cm.minutes
FROM airfryers AS a
JOIN airfryer_modes AS am ON a.id = am.airfryer_id
JOIN cooking_modes AS cm ON cm.id = am.mode_id
WHERE cm.name = 'Піца'
ORDER BY a.price_uah;

-- 5) LEFT JOIN (пошук «без пари»: WHERE ... IS NULL).
-- Питання: Які подарункові аксесуари з довідника не входять у комплект до жодної моделі?
-- Результат: порожньо — аксесуарів без моделі немає.
SELECT acc.id, acc.name
FROM accessories AS acc
LEFT JOIN airfryer_accessories AS aa ON acc.id = aa.accessory_id    
WHERE aa.airfryer_id IS NULL;

-- 6) LEFT JOIN (скільки режимів і подарункових аксесуарів у кожної моделі, відсортувати за зростанням цін)
-- Результат: 10 моделей із кількістю режимів (від 4 до 7) і подарункових аксесуарів (від 1 до 4), відсортованих 
---від найдешевшої до найдорожчої.
SELECT a.id,
       a.model,
       a.price_uah,
       COUNT(DISTINCT am.mode_id) AS modes_count,
       COUNT(DISTINCT aa.accessory_id) AS gifts_count 
FROM airfryers AS a
LEFT JOIN airfryer_modes AS am ON a.id = am.airfryer_id
LEFT JOIN airfryer_accessories AS aa ON a.id = aa.airfryer_id
GROUP BY a.id, a.model, a.price_uah
ORDER BY a.price_uah;

-- ===== С3. Агрегати і GROUP BY =====

-- 7) Питання: Скільки режимів приготування підтримує кожна модель аерофритюрниці?
-- Результат: 10 моделей із кількістю режимів від 4 до 7 (лідери: Cosori Dual Blaze та Ninja Foodi Max по 7 режимів).
SELECT a.model, COUNT(am.mode_id) AS modes_count
FROM airfryers AS a
LEFT JOIN airfryer_modes AS am ON a.id = am.airfryer_id
GROUP BY a.id, a.model
ORDER BY modes_count DESC;

-- 8) Питання: Які моделі мають у комплекті 2 або більше подарункових аксесуарів?
--   Результат: 8 моделей із кількістю аксесуарів від 2 до 4 (найбільше у Cosori Dual Blaze: 4 шт.).
SELECT a.model, COUNT(aa.accessory_id) AS gifts_count
FROM airfryers AS a
JOIN airfryer_accessories AS aa ON a.id = aa.airfryer_id
GROUP BY a.id, a.model
HAVING COUNT(aa.accessory_id) >= 2
ORDER BY gifts_count DESC;