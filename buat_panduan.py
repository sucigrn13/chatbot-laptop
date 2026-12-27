from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

S = getSampleStyleSheet()
NOTE = "Disusun tim proyek dengan bantuan AI. Bukan dokumen resmi pabrikan; verifikasi sebelum digunakan."
DOCS = {
 "panduan-spesifikasi": ("Panduan Pemilihan Spesifikasi Laptop", [
  ("Batas minimum Windows 11", "Prosesor 64-bit 1 GHz dengan 2 inti dan termasuk daftar prosesor yang didukung, RAM 4 GB, penyimpanan 64 GB, UEFI Secure Boot, TPM 2.0. Ini batas minimum, bukan rekomendasi nyaman."),
  ("Kuliah dan kantor", "Saran: prosesor kelas menengah 4 inti atau lebih, RAM 8 GB (16 GB lebih awet), SSD 256-512 GB, layar Full HD."),
  ("Pemrograman", "Saran: prosesor 6 inti atau lebih, RAM 16 GB, SSD 512 GB. Untuk mesin virtual, Docker, atau emulator Android, pertimbangkan RAM 32 GB."),
  ("Desain grafis dan penyuntingan video", "Saran: prosesor 6-8 inti, RAM 16-32 GB, SSD 512 GB-1 TB, GPU diskrit, layar dengan cakupan sRGB mendekati 100%. Cek syarat resmi aplikasi yang dipakai."),
  ("Sebelum membeli atau upgrade", "Cek apakah RAM disolder, jumlah slot, kapasitas maksimum, dan jenis slot SSD (SATA atau NVMe, ukuran M.2) pada manual model tersebut.")]),
 "panduan-perawatan": ("SOP Perawatan dan Troubleshooting Dasar Laptop", [
  ("Keselamatan", "Baterai kembung, bau terbakar, atau asap: hentikan pemakaian, cabut charger bila aman, jangan menekan atau menusuk baterai, bawa ke teknisi. Terkena cairan: matikan segera, cabut charger, jangan dinyalakan untuk mencoba, bawa ke teknisi."),
  ("Perawatan rutin", "Jaga ventilasi tidak tertutup, bersihkan debu dengan laptop mati, gunakan charger yang sesuai, perbarui sistem dan driver, cadangkan data secara berkala."),
  ("Panas berlebih", "Pakai di permukaan keras, periksa proses yang membebani CPU lewat Task Manager, bersihkan lubang udara. Jika tetap mati sendiri, periksa kipas dan pasta termal di teknisi."),
  ("Layar biru", "Catat stop code, lepas perangkat eksternal baru, perbarui atau kembalikan driver, jalankan Windows Memory Diagnostic, periksa kesehatan penyimpanan. Cadangkan data lebih dulu."),
  ("Tidak menyala", "Periksa stopkontak, adaptor, dan lampu indikator. Lepas perangkat eksternal. Catat pola bunyi atau kedipan lalu cocokkan dengan manual model tersebut.")]),
}
for name, (title, sections) in DOCS.items():
    story = [Paragraph(title, S["Title"]), Paragraph(NOTE, S["Italic"])]
    for head, body in sections:
        story += [Paragraph(head, S["Heading2"]), Paragraph(body, S["Normal"])]
    SimpleDocTemplate(f"data/{name}.pdf").build(story)
