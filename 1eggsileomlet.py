# 1. Adım: Modülü içe aktarma
import sqlite3

# 2. Adım: Veri tabanı ile bağlantı kurma (recipes.db)
conn = sqlite3.connect('recipes.db')

# 3. Adım: Bir cursor (imleç) oluşturma
cur = conn.cursor()

# 4. Adım: Tabloyu oluşturma (Eğer yoksa oluşturacak şekilde güncelledim)
cur.execute('''CREATE TABLE IF NOT EXISTS recipes (name, cook_time, ingredients, difficulty)''')

# 5. Adım: Veri listesini hazırlama ve tabloyu verilerle doldurma (INSERT)
# Omlet tarifini ve yumurta odaklı alternatifleri listeye ekledik
recipes_data = [
    ('1Eggs ile Klasik Omlet', '5 minutes', '1 Eggs, Butter, Salt, Pepper', 1),
    ('Peynirli Omlet', '7 minutes', '2 Eggs, Cheese, Butter, Salt', 2),
    ('Yumurtalı Ekmek', '10 minutes', '3 Eggs, Bread, Milk, Butter', 2)
]
cur.executemany('INSERT INTO recipes VALUES (?,?,?,?)', recipes_data)

# 6. Adım: Tablodaki bir satırı güncelleme (UPDATE)
# Sezar Salatası yerine '1Eggs ile Klasik Omlet' tarifinin zorluğunu güncelliyoruz
cur.execute('UPDATE recipes SET difficulty = 1 WHERE name = ?', ('1Eggs ile Klasik Omlet',))

# 7. Adım: Tablodaki bir satırı silen komut (DELETE)
# Listeyi temiz tutmak için Yumurtalı Ekmek tarifini siliyoruz
cur.execute('DELETE FROM recipes WHERE name = ?', ('Yumurtalı Ekmek',))

# 8. Adım: Tablonun tüm satırlarının çıktısını alma (SELECT)
for row in cur.execute('SELECT * FROM recipes'):
    print(row)

# 9. Adım: Değişiklikleri diske kaydetme (COMMIT)
conn.commit()

# 10. Adım: Veritabanı bağlantısını kapatma (CLOSE)
conn.close()