import discord
from discord.ext import commands
from discord import ui  # Modal ve Butonlar için gerekli kütüphane
# Yapılandırma ve Veri Tabanı yönetim sınıflarını içeri aktarıyoruz
from config import DATABASE, TOKEN
from logic import DB_Manager

# Discord API için gerekli içerik ve mesaj okuma izinlerini (Intents) tanımlıyoruz
intents = discord.Intents.default()
intents.message_content = True

# Bot nesnesini oluşturuyor ve komut önekini (!) olarak belirliyoruz
bot = commands.Bot(command_prefix='!', intents=intents)
db = DB_Manager(DATABASE)

# =============================================================
# 🗔 1. YAPI: MODAL PENCERE (FORM) TANIMLAMASI
# =============================================================
class ProjeEkleModal(ui.Modal, title="Yeni Proje Ekle"):
    """Kullanıcının karşısına açılacak olan form penceremiz."""
    # Form alanlarını oluşturuyoruz
    proje_adi = ui.TextInput(label="Proje Adı", placeholder="Örn: Discord Portföy Botu", max_length=50)
    proje_aciklama = ui.TextInput(label="Proje Açıklaması", style=discord.TextStyle.long, placeholder="Projenizi detaylıca açıklayın...", max_length=200)
    proje_link = ui.TextInput(label="GitHub Depo Linki", placeholder="https://github.com/...", required=True)

    async def on_submit(self, interaction: discord.Interaction):
        """Kullanıcı formdaki 'Gönder' butonuna bastığında çalışan kısım."""
        user_id = interaction.user.id
        isim = self.proje_adi.value
        aciklama = self.proje_aciklama.value
        link = self.proje_link.value
        
        try:
            # logic.py içindeki add_project metodunu çalıştırıyoruz (Varsayılan durum_id = 1)
            db.add_project(user_id, isim, aciklama, link, status_id=1)
            await interaction.response.send_message(f"✅ **{isim}** adlı projeniz başarıyla portföyünüze eklendi!", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"❌ Proje eklenirken bir hata oluştu: {e}", ephemeral=True)

# =============================================================
# 🔘 2. YAPI: MODALİ TETİKLEYECEK BUTON (VIEW)
# =============================================================
class ProjeEkleButonView(ui.View):
    """Kullanıcıya gönderilecek olan yeşil buton tasarımı."""
    def __init__(self):
        super().__init__(timeout=None) # Butonun süresi hiç dolmasın

    @ui.button(label="🚀 Formu Aç ve Proje Ekle", style=discord.ButtonStyle.green)
    async def buton_tetik(self, interaction: discord.Interaction, button: ui.Button):
        # Butona basan kişiye yukarıda oluşturduğumuz Modal penceresini fırlatıyoruz
        await interaction.response.send_modal(ProjeEkleModal())

# =============================================================
# 🤖 3. YAPI: BOT OLAYLARI VE KOMUTLARI
# =============================================================
@bot.event
async def on_ready():
    """Bot Discord sunucularına başarıyla bağlandığında tetiklenen olay işleyici."""
    db.create_tables()      # Tablolar yoksa otomatik oluşturulur
    db.default_insert()     # Varsayılan durumlar ve beceriler yüklenir
    print(f'🤖 {bot.user.name} başarıyla başlatıldı ve göreve hazır!')


@bot.command()
async def merhaba(ctx):
    """Kullanıcıyı etiketleyerek selamlayan test komutu."""
    await ctx.send(f'Selam {ctx.author.mention}! Portföy botu tıkır tıkır çalışıyor. 🚀')


@bot.command()
async def ekle(ctx):
    """[YENİ]: Kullanıcıya modal formu açabilmesi için butonlu bir mesaj gönderir."""
    view = ProjeEkleButonView()
    await ctx.send("📋 Portföyünüze yeni bir proje eklemek için aşağıdaki butona tıklayın:", view=view)


@bot.command()
async def proje_ekle(ctx, isim: str, aciklama: str, link: str):
    """
    Kullanıcının portföyüne manuel (yazı ile) yeni bir proje ekler.
    Kullanımı: !proje_ekle "Proje Adı" "Açıklama" "GitHub Linki"
    """
    user_id = ctx.author.id
    try:
        db.add_project(user_id, isim, aciklama, link, status_id=1)
        await ctx.send(f"✅ **{isim}** adlı projen başarıyla portföyüne eklendi!")
    except Exception as e:
        await ctx.send(f"❌ Proje eklenirken bir hata oluştu: {e}")


@bot.command()
async def aciklama_guncelle(ctx, proje_id: int, yeni_aciklama: str):
    """
    [EK GÖREV]: Mevcut bir projenin açıklama metnini günceller.
    Kullanımı: !aciklama_guncelle 1 "Yeni harika açıklama metni"
    """
    try:
        sql = "UPDATE projects SET description = ? WHERE project_id = ?"
        db._DB_Manager__executemany(sql, [(yeni_aciklama, proje_id)])
        await ctx.send(f"📝 {proje_id} ID'li projenin açıklaması başarıyla güncellendi!")
    except Exception as e:
        await ctx.send(f"❌ Açıklama güncellenirken bir hata oluştu: {e}")


@bot.command()
async def beceri_ekle(ctx, proje_id: int, beceri: str):
    """
    Belirtilen ID'ye sahip projeye yeni bir teknoloji/beceri bağlar.
    Kullanımı: !beceri_ekle 1 "Python"
    """
    try:
        db.add_skill_to_project(proje_id, beceri)
        await ctx.send(f"✅ **{beceri}** becerisi {proje_id} ID'li projene başarıyla tanımlandı!")
    except Exception as e:
        await ctx.send(f"❌ Beceri eklenirken bir hata oluştu: {e}")


@bot.command()
async def projelerim(ctx):
    """Kullanıcının veri tabanındaki tüm projelerini, durumlarını ve becerilerini listeleyen ana komut."""
    user_id = ctx.author.id
    projeler = db.get_user_projects(user_id)
    
    if not projeler:
        await ctx.send("🔍 Portföyünüzde henüz hiç proje bulunamadı. `!ekle` yazarak ilk adımı atabilirsiniz!")
        return
        
    mesaj = f"📋 **{ctx.author.name} Kullanıcısının Geliştirici Portföyü:**\n\n"
    
    for projen in projeler:
        p_id, isim, aciklama, link, durum = projen
        beceriler_listesi = db.get_project_skills(p_id)
        kullanilan_beceriler = ", ".join(beceriler_listesi) if beceriler_listesi else "Henüz bir beceri girilmedi."
        
        # Markdown formatında okunabilir bir çıktı hazırlıyoruz
        mesaj += f"🆔 **ID:** {p_id} | 🚀 **Proje İsmi:** {isim}\n"
        mesaj += f"📝 **Açıklama:** {aciklama}\n"
        mesaj += f"🔗 **Bağlantı:** {link}\n"
        mesaj += f"📊 **Durum:** `{durum}`\n"
        mesaj += f"🛠️ **Kullanılan Teknolojiler:** `{kullanilan_beceriler}`\n"
        mesaj += "--------------------------------------\n"
        
    await ctx.send(mesaj)

if __name__ == "__main__":
    bot.run(TOKEN)