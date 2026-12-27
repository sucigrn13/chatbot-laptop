# Chatbot Konsultasi Hardware Laptop (RAG)
Butuh Python 3.10+ dan API key dari https://aistudio.google.com

1. `python -m venv .venv` lalu aktifkan (Windows: `.venv\Scripts\activate`; Linux/Mac: `source .venv/bin/activate`)
2. `pip install -r requirements.txt`
3. Salin `.env.example` menjadi `.env`, isi API key
4. `python unduh.py` (manual pabrikan; panduan tim sudah ada di `data/`)
5. `python rag.py` (indexing)
6. `streamlit run app.py`
7. Pengujian: `python evaluasi.py`, lalu isi kolom status di `hasil.csv`

Jika isi PDF atau model embedding diganti, hapus folder `chroma_db/` lalu indexing ulang.

## Sumber data
Tuliskan judul dan tautan resmi setiap dokumen di sini.
- Manual Lenovo, Dell, HP, ASUS, Acer: tautan ada di `unduh.py` (Acer dari salinan situs toko).
- `data/panduan-*.pdf`: disusun tim dengan bantuan AI (`buat_panduan.py`), perlu diverifikasi.
