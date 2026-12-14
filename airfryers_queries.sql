--База: airfryers.db

-- ===== C1. Три SELECT з WHERE, ORDER BY або LIMIT =====
-- 1) Усі моделі аерогрилів, відсортовані від найдешевших до найдорожчих
---   Результат:
SELECT *
FROM airfryers
ORDER BY price_uah;

-- 2) Питання: Які автоматичні режими (is_manual = 0) 
-- мають температуру 180°C і більше, відсортовані за часом приготування від найшвидшого?
SELECT name, temp_c, minutes
FROM cooking_modes
WHERE is_manual = 0 AND temp_c >= 180
ORDER BY minutes ASC;

-- 3) Питання: Які 2 найдорожчі моделі аерофритюрниць у каталозі?
--    Результат: 
SELECT model, price_uah
FROM airfryers
ORDER BY price_uah DESC
LIMIT 2;

-- ===== C2. Два JOIN =====

-- 4) INNER JOIN. Питання: Які моделі підтримують режим "Піца" та выдсортувати за зростанням цыни?
--    Результат: 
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

-- 5) LEFT JOIN (скільки режимів і подарункових аксесуарів у кожної моделі, выдсортувати за зростанням цын)
--    Результат: 
SELECT acc.id, acc.name
FROM accessories AS acc
LEFT JOIN airfryer_accessories AS aa ON acc.id = aa.accessory_id
WHERE aa.airfryer_id IS NULL;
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

-- 6) Питання: Скільки режимів приготування підтримує кожна модель аерофритюрниці?
-- Результат: 
SELECT a.model, COUNT(am.mode_id) AS modes_count
FROM airfryers AS a
LEFT JOIN airfryer_modes AS am ON a.id = am.airfryer_id
GROUP BY a.id, a.model
ORDER BY modes_count DESC;

-- 7) Питання: Які моделі мають у комплекті 2 або більше подарункових аксесуарів?
--   Результат: 
SELECT a.model, COUNT(aa.accessory_id) AS gifts_count
FROM airfryers AS a
JOIN airfryer_accessories AS aa ON a.id = aa.airfryer_id
GROUP BY a.id, a.model
HAVING COUNT(aa.accessory_id) >= 2
ORDER BY gifts_count DESC;



