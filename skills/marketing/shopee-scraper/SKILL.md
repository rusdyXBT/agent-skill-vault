---
name: shopee-scraper
description: Ambil data produk Shopee (foto semua variasi, deskripsi, trending, flash sale, toko, review) tanpa browser/captcha/login/key, pakai tools omkarcloud/shopee-scraper yang disalin di folder skill ini. Pakai saat owner/editor kasih link produk Shopee dan butuh foto/bahan affiliate, atau cari produk trending/flash sale.
---

# Shopee Scraper

Tools: salinan https://github.com/omkarcloud/shopee-scraper (MIT) di folder ini.
Sudah dites 22 Des 2026: produk FYNE Fougeroyale keluar 9 foto utama + 4 foto variasi.

## Jalanin
```bash
cd ~/workspace/custom-skills/shopee-scraper
python3 -m venv .venv            # sekali saja
.venv/bin/pip install -r requirements.txt
PORT=18000 .venv/bin/python run.py
```

## Ambil produk dari link
Link pendek: `curl -sL -o /dev/null -w "%{url_effective}" <link>` -> ambil
`opaanlp/<shop_id>/<item_id>`. Lalu:
```bash
curl "http://localhost:18000/products/details?product=<shop_id>.<item_id>&country=id"
```
Foto: `images[]` + `variations[].options[].image`, unduh curl dari CDN Shopee.
Harga/stok/terjual di detail produk bisa kosong (Shopee gate login).

## Endpoint lain
`/deals/flash-sale`, `/products/trending`, `/shops/details`, `/shops/reviews`,
`/shops/categories`, `/shops/official`, `/search/autocomplete`,
`/search/trending`, `/categories/list` — semua terima `country=id`.

## Aturan
- Jangan pakai browser cloud buat Shopee foto/data, pakai tools ini.
- Jangan ubah isi tools kecuali owner perintah; update = clone ulang dari GitHub.
