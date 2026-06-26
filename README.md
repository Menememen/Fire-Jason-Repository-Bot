# 🤖 Discord Portföy Botu (Portfolio Bot) 🚀

![GitHub repo size](https://img.shields.io/github/repo-size/Menememen/Fire-Jason-Repository-Bot?color=brightgreen)
![GitHub last commit](https://img.shields.io/github/last-commit/Menememen/Fire-Jason-Repository-Bot?color=blue)
![Discord](https://img.shields.io/badge/Discord-Bot-7289DA?style=flat&logo=discord&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%2B-FFD43B?style=flat&logo=python&logoColor=blue)
![SQLite3](https://img.shields.io/badge/SQLite3-Veritabanı-003B57?style=flat&logo=sqlite&logoColor=white)

---

## 🌟 Proje Hakkında
Bu proje, geliştiricilerin ürettiği projeleri, kullandıkları teknolojileri ve mevcut geliştirme durumlarını **Discord** üzerinden şık bir şekilde sergilemelerini sağlayan **akıllı bir portföy yönetim botudur**. 

Sıradan botların aksine, **modern UI (Butonlar ve Modal Formlar)** ile donatılmıştır! Kullanıcılar karmaşık komutlar yazmak yerine tek bir butona basarak form üzerinden projelerini ekleyebilirler.

---

## ✨ Öne Çıkan Mühendislik Özellikleri

* **🗔 Discord Modalları (Formlar):** Tırnak işaretlerini karıştırmaya son! Form arayüzü sayesinde güvenli ve hatasız veri girişi.
* **🔘 Etkileşimli Butonlar:** Dinamik ve kullanıcı dostu arayüz deneyimi.
* **🗄️ SQLite3 İlişkisel Veritabanı:** Projeler, durumlar ve beceriler tabloları `FOREIGN KEY` ve `LEFT JOIN` mimarisiyle birbirine bağlıdır.
* **🛡️ Güvenli Altyapı:** `try-except` blokları sayesinde veri tabanı kilitlenmelerine karşı korumalı ve çökmez sistem.

---

## 🛠️ Kullanılan Teknolojiler ve Kütüphaneler

* **Python 3** (Ana Programlama Dili)
* **Discord.py** (Bot API ve Arayüz Bileşenleri)
* **SQLite3** (Veri Saklama ve İlişkisel Sorgular)

---

## 🎮 Bot Komutları ve Kullanımı

| Komut | Açıklama |
| :--- | :--- |
| `!merhaba` | Botun aktiflik durumunu kontrol eden test komutu. |
| `!ekle` | Ekrana **"Proje Ekleme Formunu"** açan sihirli yeşil butonu fırlatır! |
| `!projelerim` | Veritabanında kayıtlı tüm projelerinizi şık bir markdown tasarımıyla listeler. |
| `!beceri_ekle [ID] [Beceri]` | Projenize `Python`, `SQL` gibi teknolojileri bağlamanızı sağlar. |
| `!aciklama_guncelle [ID] "[Yeni_Metin]"` | Mevcut projenizin detaylarını veya durumunu günceller. |

---

## 📸 Bot Ekran Görüntüleri

> 💡 *İpucu: Klasörüne botun çalışırken çektiğin ekran görüntülerini ekleyip buradaki linkleri güncelleyebilirsin!*

### 1. Form Tetikleyici Buton Arayüzü
`!ekle` komutu verildiğinde botun gönderdiği modern buton yapısı:
