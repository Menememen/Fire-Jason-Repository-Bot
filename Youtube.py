import sqlite3

# ==========================================
# 1. ADIM: Bağlantı ve Tablo Oluşturma (CREATE)
# ==========================================
# 'youtube_favorites.db' adında bir veri tabanı dosyası oluşturuyoruz
con = sqlite3.connect("youtube_favorites.db")
cur = con.cursor()

# Tabloyu oluşturuyoruz (İstenen 6 sütun dahil edildi)
cur.execute("""
    CREATE TABLE IF NOT EXISTS favorites(
        video_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        url TEXT NOT NULL,
        author TEXT,
        published_date TEXT,
        description TEXT
    )
""")
print("✅ 'favorites' tablosu başarıyla oluşturuldu!")
print("-" * 60)


# ==========================================
# 2. ADIM: 3 Tane Favori Video Ekleme (INSERT)
# ==========================================
# Test edebilmek için tablomuzu 3 harika video verisiyle dolduruyoruz
videos_data = [
    ("Python SQL ve Veri Tabanı Eğitimi", "https://youtube.com/watch?v=sql101", "Yazılım Akademisi", "2024-05-10", "Sıfırdan SQLite3 kullanımı."),
    ("Discord Bot Yapımı 2026", "https://youtube.com/watch?v=bot2026", "Kod Dünyası", "2026-01-15", "Dinamik çeviri botu rehberi."),
    ("Uzay Zaman ve Karadelikler", "https://youtube.com/watch?v=space99", "Bilim Kanalı", "2025-11-20", "Evrenin en gizemli yapıları.")
]

# executemany ile verileri toplu halde yerleştiriyoruz (video_id otomatik artacak)
cur.executemany("""
    INSERT INTO favorites (title, url, author, published_date, description) 
    VALUES (?, ?, ?, ?, ?)
""", videos_data)

con.commit() # Verileri kalıcı olarak kaydettik
print("✅ 3 adet favori video tabloya başarıyla eklenedi!")
print("-" * 60)


# ==========================================
# 3. ADIM: Tüm Verilerin Çıktısını Alma (SELECT)
# ==========================================
print("📋 TABLODAKİ TÜM VERİLERİN İLK HALİ:")

def videoları_listele():
    cur.execute("SELECT * FROM favorites")
    tum_videolar = cur.fetchall()
    for video in tum_videolar:
        print(f"ID: {video[0]} | Başlık: {video[1]} | Kanal: {video[3]} | Tarih: {video[4]}")

videoları_listele()
print("-" * 60)


# ==========================================
# 4. ADIM: Bir Girişi Değiştirme (UPDATE)
# ==========================================
print("🔄 1 numaralı videonun başlığı ve açıklaması güncelleniyor...")

# ID'si 1 olan videonun bilgilerini güncelliyoruz
cur.execute("""
    UPDATE favorites 
    SET title = "İleri Seviye Python ve SQLite3 Rehberi", 
        description = "Gelişmiş veri tabanı mimarileri." 
    WHERE video_id = 1
""")
con.commit()

print("📋 GÜNCELLEME SONRASI YENİ TABLO:")
videoları_listele()
print("-" * 60)


# ==========================================
# 5. ADIM: Bir Kaydı Silme (DELETE)
# ==========================================
print("❌ 3 numaralı video (Uzay Zaman) tablodan siliniyor...")

# ID'si 3 olan kaydı tablodan tamamen uçuruyoruz
cur.execute("DELETE FROM favorites WHERE video_id = 3")
con.commit()

print("📋 SİLME İŞLEMİ SONRASI TABLONUN SON HALİ:")
videoları_listele()
print("-" * 60)


# Bağlantıyı güvenli bir şekilde kapatıyoruz
con.close()
print("🚀 Tüm SQL görevleri başarıyla tamamlandı, veri tabanı kapatıldı!")