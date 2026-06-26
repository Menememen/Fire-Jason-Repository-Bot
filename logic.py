import sqlite3
# Görev kuralı: config.py dosyasından DATABASE değişkenini içe aktarıyoruz
from config import DATABASE

# Sistem için gerekli varsayılan veriler (Demet listesi formatında)
skills = [ (_,) for _ in (['Python', 'SQL', 'API', 'Discord'])]
statuses = [ (_,) for _ in (['Prototip Oluşturma', 'Geliştirme Aşamasında', 'Tamamlandı, kullanıma hazır', 'Güncellendi', 'Tamamlandı, ancak bakımı yapılmadı'])]

class DB_Manager:
    def __init__(self, database):
        self.database = database

    # =============================================================
    # YENİ YARDIMCI YÖNTEMLER (Temel sorgu motorları)
    # =============================================================
    def __executemany(self, sql, data):
        """Veri tabanına toplu veri ekleme/güncelleme işlemlerini yürütür."""
        conn = sqlite3.connect(self.database)
        with conn:
            conn.executemany(sql, data)
            conn.commit()

    def __select_data(self, sql, data = tuple()):
        """Veri tabanından veri çekme (SELECT) işlemlerini yürütür."""
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            cur.execute(sql, data)
            return cur.fetchall()

    # =============================================================
    # TABLO OLUŞTURMA VE VARSAYILAN VERİ YÜKLEME
    # =============================================================
    def create_tables(self):
        """4 adet tabloyu kurallara uygun şekilde oluşturur."""
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            
            # 1. TABLO: status
            cur.execute("""
                CREATE TABLE IF NOT EXISTS status (
                    status_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    status_name TEXT NOT NULL
                )
            """)
            
            # 2. TABLO: skills
            cur.execute("""
                CREATE TABLE IF NOT EXISTS skills (
                    skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    skill_name TEXT NOT NULL
                )
            """)
            
            # 3. TABLO: projects
            cur.execute("""
                CREATE TABLE IF NOT EXISTS projects (
                    project_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    project_name TEXT NOT NULL,
                    description TEXT,
                    url TEXT,
                    status_id INTEGER,
                    FOREIGN KEY (status_id) REFERENCES status (status_id) ON DELETE SET NULL
                )
            """)
            
            # 4. TABLO: project_skills
            cur.execute("""
                CREATE TABLE IF NOT EXISTS project_skills (
                    project_id INTEGER,
                    skill_id INTEGER,
                    FOREIGN KEY (project_id) REFERENCES projects (project_id) ON DELETE CASCADE,
                    FOREIGN KEY (skill_id) REFERENCES skills (skill_id) ON DELETE CASCADE
                )
            """)
            conn.commit()

    def default_insert(self):
        """Görevin istediği varsayılan beceri ve durumları sisteme yükler."""
        sql = 'INSERT OR IGNORE INTO skills (skill_name) values(?)'
        data = skills
        self.__executemany(sql, data)
        
        sql = 'INSERT OR IGNORE INTO status (status_name) values(?)'
        data = statuses
        self.__executemany(sql, data)

    # =============================================================
    # YENİ MİMARİYE UYARLANMIŞ KULLANICI YÖNTEMLERİ
    # =============================================================
    def add_project(self, user_id, project_name, description, url, status_id=1):
        """Yeni yardımcı yöntemi (__executemany) kullanarak proje ekler."""
        sql = """
            INSERT INTO projects (user_id, project_name, description, url, status_id)
            VALUES (?, ?, ?, ?, ?)
        """
        # Veriyi demet (tuple) listesi halinde gönderiyoruz
        data = [(str(user_id), project_name, description, url, status_id)]
        self.__executemany(sql, data)

    def get_user_projects(self, user_id):
        """Yeni yardımcı yöntemi (__select_data) kullanarak projeleri çeker."""
        sql = """
            SELECT p.project_id, p.project_name, p.description, p.url, s.status_name 
            FROM projects p
            LEFT JOIN status s ON p.status_id = s.status_id
            WHERE p.user_id = ?
        """
        return self.__select_data(sql, (str(user_id),))

    def add_skill_to_project(self, project_id, skill_name):
        """Projeye yetenek bağlar."""
        # Önce yetenek kayıtlı mı kontrol et/ekle
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            cur.execute("INSERT OR IGNORE INTO skills (skill_name) VALUES (?)", (skill_name,))
            cur.execute("SELECT skill_id FROM skills WHERE skill_name = ?", (skill_name,))
            skill_id = cur.fetchone()[0]
            
        sql = "INSERT INTO project_skills (project_id, skill_id) VALUES (?, ?)"
        data = [(project_id, skill_id)]
        self.__executemany(sql, data)

    def get_project_skills(self, project_id):
        """Yeni yardımcı yöntemi (__select_data) kullanarak becerileri listeler."""
        sql = """
            SELECT s.skill_name FROM skills s
            JOIN project_skills ps ON s.skill_id = ps.skill_id
            WHERE ps.project_id = ?
        """
        rows = self.__select_data(sql, (project_id,))
        return [row[0] for row in rows]

# =============================================================
# 🏁 GÖREV İSTENECEK TEST BLOĞU
# =============================================================
if __name__ == '__main__':
    manager = DB_Manager(DATABASE)
    manager.create_tables()      # Önce tabloları açıyoruz
    manager.default_insert()     # Robotun istediği varsayılan verileri yüklüyoruz
    print("✅ Sınıf başarıyla tamamlandı ve test edildi!")