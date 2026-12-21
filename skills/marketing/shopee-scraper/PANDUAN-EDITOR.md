# Shopee Scraper — panduan editor

Tools lengkap dari https://github.com/omkarcloud/shopee-scraper (MIT, tanpa API key,
tanpa browser, tanpa captcha, tanpa login). Sudah dites 22 Des 2026 pakai produk
FYNE Fougeroyale: keluar nama, deskripsi, 9 foto utama + 4 foto variasi = 13 foto.

## Pasang (sekali)
```bash
cd shopee-scraper
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Jalanin
```bash
.venv/bin/python run.py
# server jalan di http://localhost:8000
```

## Ambil data + foto produk
Dari link Shopee, ambil ID toko dan ID produknya
(contoh link produk .../product/1536076631/43079851060,
link pendek s.shopee.co.id dibuka dulu pakai curl -sL -o /dev/null -w "%{url_effective}").

```bash
curl "http://localhost:8000/products/details?product=1536076631.43079851060&country=id"
```

Hasil JSON: `name`, `description`, `images` (foto utama),
`variations[].options[].image` (foto tiap variasi), `shop`, dll.
Unduh tiap URL foto pakai curl biasa, itu CDN Shopee langsung.

## Aturan
- Jangan buka Shopee pakai browser cloud buat ambil foto, pakai tools ini.
- Harga/stok/terjual bisa kosong, Shopee cuma kasih ke yang login. Foto tetap lengkap.
- Kalau server error, lapor error persisnya, jangan ganti cara sendiri.
