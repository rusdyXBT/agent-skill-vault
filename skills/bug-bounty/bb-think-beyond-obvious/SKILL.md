<!-- Copied into Agent Skill Vault. Source: bundle Dossier (no original link recorded) | License: unknown unless stated in the skill itself. -->

# bb-think-beyond-obvious — Mindset Berburu Dalam (adaptasi tim)

Sumber: https://github.com/emadshanab/Think-Beyond-the-Obvious-be-ambitious (direktif prompt, tanpa lisensi tercatat — diadaptasi ringkas). Cara pasang: file adaptasi tim ini.

Kapan dipakai: awal F1 dan tiap kali lead habis/KILL beruntun — pemicu ganti hipotesis, bukan berhenti.

## Inti
- Scanner bersih BUKAN berarti aman. Yang dibayar program adalah yang scanner lewatkan: business logic, trust boundary, otorisasi, fungsi tersembunyi.
- Tiap perilaku menarik → minimal 3 hipotesis serangan berbeda sebelum ditinggal. Satu hipotesis KILL bukan lead KILL.
- Prioritas kelas bernilai: ATO/pre-ATO, IDOR/BOLA + privesc, business logic (uang/kuota/state), OAuth/SSO/reset, SSRF integrasi, race condition, upload/file-processing, rantai celah kecil jadi dampak besar.
- Tanya terus: siapa aktornya, apa yang dia percaya, apa yang terjadi kalau urutan/identitas/jumlah diubah, state apa yang menghidupkan kembali lead yang KILL.
- Verifikasi independen sebelum klaim; dampak harus ke korban nyata dan kelasnya dibayar program (check BERBAYAR workflow).
- Habis target: catat yang terlewat + kenapa; jangan ulangi pass dangkal yang sama di target berikut.
