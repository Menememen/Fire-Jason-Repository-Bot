import sqlite3

con = sqlite3.connect("marvel_universe.db")
cur = con.cursor()

# 1. TAKIMLAR TABLOSU (Takım ID'si Birincil Anahtar - PK)
cur.execute("""
    CREATE TABLE IF NOT EXISTS teams(
        team_id INTEGER PRIMARY KEY AUTOINCREMENT,
        team_name TEXT NOT NULL,
        description TEXT
    )
""")

# 2. SÜPER KAHRAMANLAR TABLOSU (team_id Yabancı Anahtar - FK)
cur.execute("""
    CREATE TABLE IF NOT EXISTS superheroes(
        hero_id INTEGER PRIMARY KEY AUTOINCREMENT,
        hero_name TEXT NOT NULL,
        power TEXT,
        team_id INTEGER,
        FOREIGN KEY (team_id) REFERENCES teams(team_id)
    )
""")

# ==========================================
# VERİLERİ EKLEYELİM
# ==========================================

# Önce takımları ekliyoruz (ID'ler otomatik 1 ve 2 olacak)
cur.execute("INSERT INTO teams (team_name, description) VALUES ('Avengers', 'Dünyanın En Güçlü Kahramanları')")
cur.execute("INSERT INTO teams (team_name, description) VALUES ('X-Men', 'Mutant Koruyucular')")

# Şimdi kahramanları eklerken team_id ile onları takımlara bağlıyoruz
# Iron Man -> Avengers (team_id: 1)
# Wolverine -> X-Men (team_id: 2)
cur.execute("INSERT INTO superheroes (hero_name, power, team_id) VALUES ('Iron Man', 'Zırh Teknolojisi', 1)")
cur.execute("INSERT INTO superheroes (hero_name, power, team_id) VALUES ('Wolverine', 'Yenilenme ve Pençeler', 2)")

con.commit()
con.close()
print("🚀 Süper kahramanlar ve takımlar veri tabanı başarıyla birbirine bağlandı!")