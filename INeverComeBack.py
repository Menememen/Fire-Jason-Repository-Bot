import sqlite3

# ==========================================
# ADIM 1: BAĞLANTI VE TABLO OLUŞTURMA (CREATE)
# ==========================================
print("1. Adım: 'studios_v2.db' veri tabanına bağlanılıyor...")
con = sqlite3.connect("studios_v2.db")
cur = con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS movie(
        title TEXT NOT NULL,
        year INTEGER NOT NULL,
        score REAL
    )
""")
print("✅ Yeni tablo başarıyla oluşturuldu veya kontrol edildi.")
print("-" * 50)


# ==========================================
# ADIM 2: VERİ EKLEME (INSERT)
# ==========================================
print("2. Adım: Tabloya filmler ekleniyor...")

# Her çalıştırmada verilerin üst üste binip çorba olmaması için önce tabloyu boşaltıyoruz
cur.execute("DELETE FROM movie")

film_listesi = [
    ('Interstellar', 2014, 8.7),
    ('Inception', 2010, 8.8),
    ('The Matrix', 1999, 8.7),
    ('Avatar', 2009, 7.9),
    ('Gladiator', 2000, 8.5)
]
cur.executemany("INSERT INTO movie VALUES(?, ?, ?)", film_listesi)
con.commit()  # Ekleme işlemini kaydet
print("✅ İlk filmler başarıyla eklendi.")
print("-" * 50)


# ==========================================
# ADIM 3: VERİYİ GÜNCELLEME (UPDATE)
# ==========================================
print("3. Adım: Avatar filminin puanı 9.0 olarak güncelleniyor...")

cur.execute("UPDATE movie SET score = 9.0 WHERE title = 'Avatar'")
con.commit()  # Güncellemeyi kaydet
print("-" * 50)


# ==========================================
# ADIM 4: VERİ SİLME (DELETE)
# ==========================================
print("4. Adım: Puanı 8.6'dan küçük olan filmler (Gladiator vb.) siliniyor...")

cur.execute("DELETE FROM movie WHERE score < 8.6")
con.commit()  # Silme işlemini kaydet
print("-" * 50)


# ==========================================
# ADIM 5: SON HALİNİ LİSTELEME VE ÇIKTI ALMA (SELECT)
# ==========================================
print("5. Adım: Tabloda kalan ve yılı 2000 sonrası olan filmler listeleniyor:")

sorgu = cur.execute("SELECT title, year, score FROM movie WHERE year >= 2000 ORDER BY score DESC")
for film in sorgu.fetchall():
    print(f"🎬 Film: {film[0]} | Yıl: {film[1]} | IMDb: {film[2]}")
print("-" * 50)

print("🚀 'INeverComeBack.py' testi başarıyla bitti!")
print("💡 Şimdi sol menüden 'studios_v2.db' dosyasına çift tıklayarak eklentiyi açabilirsin. Tablon eksiksiz görünecek!")