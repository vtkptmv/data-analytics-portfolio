

-- === 1. Ранжування [Sub-Category у Category] та [Sub-Category загально] ===
-- Мета: визначити позицію підкатегорії всередині категорії за прибутком

SELECT
    Category, -- Категорія
    [Sub-Category], -- Підкатегорія 
    ROUND(SUM(Profit),2) AS Total_Profit, -- Загальний прибуток 
    RANK() OVER(PARTITION BY Category ORDER BY SUM(Profit) DESC) AS Category_Profit_Rank, -- Ранг підкатегорії всередині категорії
    RANK() OVER(ORDER BY SUM(Profit) DESC) AS SubCategory_Profit_Rank -- Загальний ранг підкатегорії 
FROM sales 
GROUP BY Category, [Sub-Category] -- Групування за Категорія - Підкатегорія
ORDER BY Total_Profit DESC; -- Сортування за спаданням по загальному прибутку


-- === 2. Вплив знижок на прибуток (Discount vs Profit) ===
-- Мета: групування знижок у діапазони (біни), щоб бачити загальну тенденцію.

SELECT
    CASE 
        WHEN Discount <= 0.1 THEN '0-10%'
        WHEN Discount <= 0.2 THEN '10-20%'
        WHEN Discount <= 0.3 THEN '20-30%'
        WHEN Discount <= 0.4 THEN '30-40%'
        WHEN Discount <= 0.5 THEN '40-50%'
        ELSE '50%+' 
    END AS Discount_Range, -- Діапазони знижок 
    AVG(Profit) AS Avg_Profit, -- Середній прибуток по діапазону
    SUM(Profit) AS Total_Profit, -- Загальний прибуток по діапазону
    COUNT(*) AS Num_Orders -- Кількість замовлень у кожному біні
FROM sales
GROUP BY Discount_Range -- Групування за бінованими діапазонами
ORDER BY Discount_Range; -- Для наочності, сортування від найменшої до найбільшої знижки


-- === 3. Середній чек і прибуток по регіонах ===
-- Мета: визначити середній чек та прибутковість по регіонах.
SELECT
    Region, -- Регіон
    COUNT([Order ID]) AS Num_Orders, -- Кількість замовлень
    SUM(Sales) AS Total_Sales,       -- Загальні продажі
    AVG(Sales) AS Avg_Order_Value,   -- Середній чек
    SUM(Profit) AS Total_Profit,     -- Загальний прибуток
    ROUND(SUM(Profit)/SUM(Sales)*100,2) AS Profit_Margin_Percent -- Маржа у %
FROM sales
GROUP BY Region -- Групування за регіоном 
ORDER BY Total_Profit DESC; -- Сортування за спаданням по загальному прибутку

-- === 4. 
-- Мета: знайти товари, що приносять збиток, та визначити їх позиції у категоріях
SELECT
    Category, -- Категорія 
    [Sub-Category], -- Підкатегорія 
    [Product Name] AS Product_Name, -- Назва продукту
    ROUND(SUM(Sales),2) AS Total_Sales, -- Загальні продажі
    ROUND(AVG(Discount)* 100,2) as Avg_Discount_%, -- Середній % знижки
    ROUND(SUM(Profit),2) AS Total_Profit -- Загальний прибуток
FROM sales
WHERE Profit < 0 -- Обмження полотна прибуток < 0
  -- and Category in ('') -- Можна обмежити вибірку або категорії підкатегорії 
  -- and [Product Name] like ('') -- Можна шукати по назві продукту
GROUP BY Category, [Sub-Category], [Product Name] -- Групування за Групування за Категорія - Підкатегорія - Назва товару 
ORDER BY Total_Profit ASC -- Сортування за зростанням по загальному прибутку
LIMIT 15; -- обмежуємо кількість записів -  буде виводити ТОП-15 товарів із найменшим прибутком


