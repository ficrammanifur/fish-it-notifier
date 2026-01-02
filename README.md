# 🎣 Fish It Discord Notifier
<sub>Real-Time Automated Fish Detection with OCR, AI Analysis, and Discord Integration</sub>

<p align="center">
  <img src="/placeholder.svg?height=400&width=700" alt="Fish It Discord Notifier Banner" width="700"/>
</p>

<p align="center">
  <em>Fish It Discord Notifier adalah tool otomatis berbasis Python yang mendeteksi hasil mancing di game Fish It (Roblox) menggunakan OCR, melakukan analisis cerdas terhadap rarity ikan, dan mengirimkan notifikasi real-time ke Discord lengkap dengan AI-generated insights dari Google Gemini.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/last_commit-today-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/AI-Gemini-4285F4?style=for-the-badge&logo=google-gemini&logoColor=white" />
  <img src="https://img.shields.io/badge/OCR-Tesseract-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Platform-Linux_|_Windows-00ADD8?style=for-the-badge" />
  <a href="#">
    <img src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge" alt="License: MIT" />
  </a>
</p>

---

## 📋 Daftar Isi
- [Fitur Utama](#-fitur-utama)
- [Struktur Folder](#-struktur-folder)
- [Requirement](#-requirement)
- [Konfigurasi](#-konfigurasi)
- [Cara Menjalankan](#-cara-menjalankan)
- [Roadmap](#-roadmap)
- [Author](#-author)

---

## ✨ Fitur Utama

- 🖥️ **Screen OCR Detection**
  - Mengambil area notifikasi ikan secara otomatis di tengah-atas layar.
  - Menggunakan engine **Tesseract OCR** untuk akurasi pembacaan teks yang tinggi.

- 🐟 **Smart Fish Parser**
  - Dilengkapi algoritma anti-noise untuk membersihkan hasil OCR.
  - Deteksi otomatis Nama Ikan, Berat, dan Rarity (`Common` hingga `Legendary`).

- 🔔 **Discord Webhook Notifier**
  - Pengiriman notifikasi dalam bentuk **Rich Embed**.
  - Warna border embed menyesuaikan dengan rarity ikan.
  - Dilengkapi icon ikan dan timestamp otomatis.

- 🔊 **Legendary Alarm**
  - Sistem audio alert otomatis yang berbunyi khusus saat ikan **Legendary** tertangkap.

- 🤖 **AI Analysis (Gemini)**
  - Integrasi dengan **Google Gemini AI** untuk memberikan komentar unik atau statistik terhadap hasil tangkapan.

---

## 📁 Struktur Folder

```bash
fishit-discord-notifier/
├── assets/          # Asset icon dan audio alarm
├── config/          # File konfigurasi utama
│   └── config.py
├── core/            # Logic utama aplikasi
│   ├── ai.py        # Integrasi Gemini AI
│   ├── alarm.py     # Logika sound alarm
│   ├── discord.py   # Discord webhook handler
│   ├── ocr.py       # Pemrosesan gambar & OCR
│   └── parser.py    # Logika ekstraksi teks ikan
├── debug/           # Folder output debug OCR
├── logs/            # Riwayat log tangkapan
├── main.py          # Titik masuk aplikasi
├── requirements.txt # Daftar dependensi Python
└── README.md
```

---

## ⚙️ Requirement

### System
- **OS**: Ubuntu / Linux (Direkomendasikan) atau Windows.
- **Python**: Versi **3.10+**.
- **Tesseract OCR**: Harus terinstall di sistem.

### Install Tesseract (Ubuntu)
```bash
sudo apt update
sudo apt install tesseract-ocr sox libsox-fmt-all -y
```

### Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 🔧 Konfigurasi

### 1. Discord Webhook
Buka `config/config.py` dan masukkan URL webhook Anda:
```python
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/XXXXX"
```

### 2. Gemini API Key
Buat file `.env` di root direktori:
```env
GEMINI_API_KEY=your_api_key_here
```

---

## 🚀 Cara Menjalankan

1. Aktifkan virtual environment:
   ```bash
   source venv/bin/activate
   ```
2. Jalankan program utama:
   ```bash
   python3 main.py
   ```

**Alur Kerja Program:**
1. Capture area notifikasi layar secara real-time.
2. Proses OCR untuk mengekstrak teks.
3. Parsing data ikan (Nama, Berat, Rarity).
4. Kirim notifikasi ke Discord via Webhook.
5. Trigger alarm jika rarity adalah **Legendary**.

---

## 🧪 Testing OCR & Parser
Gunakan script singkat ini untuk memvalidasi setup OCR Anda:
```bash
python3 - <<EOF
from core.ocr import extract_text
from core.parser import parse_fish

text = extract_text("test.png")
print(f"Raw Text: {text}")

fish, rarity = parse_fish(text)
print(f"Result: {fish} ({rarity})")
EOF
```

---

## 🚀 Roadmap
- [ ] Auto screen capture real-time dengan FPS lebih tinggi.
- [ ] Dashboard statistik hasil mancing berbasis web.
- [ ] Dukungan multi-monitor.
- [ ] Integrasi multi-webhook Discord.

---

## 📌 Catatan
Project ini dibuat untuk tujuan edukasi dan otomasi personal. Pastikan penggunaan tool ini mematuhi **Terms of Service (ToS)** dari game dan platform terkait.

---

## 👤 Author
**Ficram Manifur Farissa**
*Electrical Engineering Student*
Embedded Systems · AI · IoT · Automation
# fish-it-notifier
# fish-it-notifier
