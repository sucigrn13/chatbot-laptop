import csv, time
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
import streamlit as st
from rag import ask

st.set_page_config(page_title="LaptopCare AI", page_icon="💠", layout="centered")
CSS = """
.stApp{isolation:isolate;color:#EDE9FE;background:linear-gradient(160deg,#07020F,#12062A 45%,#090316 70%,#170836);
 background-size:200% 200%;animation:aurora 18s ease-in-out infinite alternate}
.stApp :is(h1,h2,h3,label p,[data-testid="stMarkdownContainer"] *,[data-testid="stText"],[data-testid="stMetricValue"]){color:#EDE9FE}
[data-testid="stHeader"],[data-testid="stBottom"]>div{background:transparent}
[data-testid="stSidebar"]{background:#0C041C;border-right:1px solid #3B1D72}
[data-testid="stSidebar"] summary{background:transparent}
.hero{display:flex;justify-content:space-between;align-items:center;gap:1.5rem;padding:1.5rem 1.75rem;
 border-radius:1rem;border:1px solid #4C2889;background:linear-gradient(120deg,#10052A,#220B52 65%,#32106E);
 box-shadow:0 8px 24px #0006}
.hero h1{margin:0;padding:0;font-size:1.9rem}
.hero p{margin:.4rem 0 0;max-width:30rem;line-height:1.55}
.chip{flex:none;position:relative;width:96px;height:96px;
 background:url("data:image/svg+xml,ICON") center/74px no-repeat;filter:drop-shadow(0 0 8px #7c3aed88)}
.chip:after{content:"";position:absolute;inset:0;border-radius:50%;border:1.5px solid transparent;
 border-top-color:#22D3EE;border-bottom-color:#C084FC;animation:spin 8s linear infinite}

/* tombol */
.stButton button,.stDownloadButton button{min-height:2.9rem;padding:.5rem .75rem;font-weight:500;
 border-radius:.75rem;border:1px solid #43247D!important;background:#170936!important;
 transition:background .2s,border-color .2s}
.stButton button:hover,.stDownloadButton button:hover{background:#261052!important;border-color:#8B5CF6!important}
.stButton button:focus-visible,.stDownloadButton button:focus-visible{outline:2px solid #22D3EE;outline-offset:2px}
.stButton button:disabled,.stDownloadButton button:disabled{border-style:dashed!important;cursor:not-allowed}
.stDownloadButton button{background:#3B1785!important;border-color:#8B5CF6!important}
.stDownloadButton button p{color:#FFF!important;font-weight:600}
.stDownloadButton button:disabled{background:#1B0C40!important}
.stDownloadButton button:disabled p{color:#C4B5FD!important}
.stButton button p,.stDownloadButton button p{font-size:.9rem;line-height:1.35}

/* ikon tombol: kecil, seragam, ada ruang di sekelilingnya */
.stButton button [data-testid="stIconMaterial"],.stDownloadButton button [data-testid="stIconMaterial"]{
 flex:0 0 1.75rem!important;width:1.75rem!important;height:1.75rem!important;display:flex!important;
 align-items:center;justify-content:center;margin:0!important;padding:0;line-height:1;
 font-size:1.05rem!important;border-radius:.5rem;background:#2E1561;color:#C4B5FD!important}
.stButton button span:has(>[data-testid="stIconMaterial"]),
.stDownloadButton button span:has(>[data-testid="stIconMaterial"]){gap:.65rem;align-items:center}
.st-key-mulai button,[data-testid="stSidebar"] :is(.stButton,.stDownloadButton) button,
.st-key-mulai button div,[data-testid="stSidebar"] :is(.stButton,.stDownloadButton) button div{
 justify-content:flex-start!important;text-align:left}
.st-key-mulai button>div,[data-testid="stSidebar"] :is(.stButton,.stDownloadButton) button>div{width:100%}
.st-key-mulai button{height:4rem}

/* menu, gaya jawaban, dan pilihan gejala: latar selalu gelap agar teks terbaca */
.stApp button:is([data-variant="pills"],[data-variant="segmented_control"],[data-testid^="stBaseButton-pills"],[data-testid^="stBaseButton-segmented_control"]){
 background:#1B0C40!important;border:1px solid #4C2889!important;min-height:2.4rem}
.stApp button:is([data-variant="pills"],[data-variant="segmented_control"],[data-testid^="stBaseButton-pills"],[data-testid^="stBaseButton-segmented_control"]) *{color:#F5F3FF!important}
.stApp button:is([data-variant="pills"],[data-variant="segmented_control"]):hover{background:#2E1561!important}
.stApp button:is([data-selected],[data-testid$="Active"]):is([data-variant="pills"],[data-variant="segmented_control"],[data-testid^="stBaseButton-"]){
 background:#5B21B6!important;border-color:#A78BFA!important}
/* kotak pilihan dan kolom ketik ikut gelap */
[data-testid="stSelectbox"] div:has(>input),[data-testid="stSelectbox"] [role="group"],[data-testid="stSelectbox"] [data-baseweb="select"]>div,
[data-testid="stChatInput"]>div,[data-testid="stChatInput"] div:has(>textarea),[data-testid="stTextInput"] div:has(>input){
 background:#1B0C40!important;border-color:#4C2889!important}
[data-testid="stSelectbox"] :is(input,div,svg),[data-testid="stTextInput"] input,[data-testid="stChatInput"] textarea{color:#F5F3FF!important}
[data-testid="stChatInput"] textarea::placeholder{color:#B4A5E0!important}
[data-testid="stChatInput"] button svg{color:#C4B5FD!important}
.st-key-menu{display:flex;justify-content:center}
[data-testid="stChatMessage"]{background:#130829f2;border:1px solid #3B1D72;border-radius:.9rem;padding:1rem}
.dots{display:flex;gap:6px;align-items:center;padding:.6rem 0}
.dots i{width:7px;height:7px;border-radius:50%;background:#A78BFA;animation:hop 1s infinite}
.dots i:nth-child(2){animation-delay:.15s}.dots i:nth-child(3){animation-delay:.3s;margin-right:8px}

/* ular geometri, dibuat samar agar tidak mengganggu tulisan */
.geo{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;opacity:.35}
.geo b{position:absolute;left:0;top:var(--y);animation:jalan var(--t) linear infinite;animation-delay:var(--d)}
.geo i{display:block;width:var(--s);height:var(--s);opacity:var(--o);background:linear-gradient(135deg,#22D3EE,#7C3AED 55%,#C026D3);
 clip-path:polygon(25% 5%,75% 5%,100% 50%,75% 95%,25% 95%,0 50%);
 animation:liuk 2.4s ease-in-out infinite alternate,spin 6s linear infinite;animation-delay:var(--d),var(--d)}
.geo b:nth-child(even) i{clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)}
@keyframes jalan{from{transform:translateX(-10vw)}to{transform:translateX(110vw)}}
@keyframes liuk{from{translate:0 -45px}to{translate:0 45px}}
@keyframes spin{to{rotate:360deg}}
@keyframes aurora{to{background-position:100% 100%}}
@keyframes hop{40%{transform:translateY(-6px)}}
/* bentuk sudut terpotong dengan garis tepi beranimasi */
.stApp :is(.stButton,.stDownloadButton) button{position:relative;isolation:isolate;overflow:hidden;
 border:0!important;border-radius:0;padding-left:1rem;padding-right:1rem;
 background:linear-gradient(90deg,#22D3EE,#8B5CF6,#E879F9,#8B5CF6,#22D3EE) 0 0/200% 100%!important;
 animation:garis 3s linear infinite;
 clip-path:polygon(14px 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,0 100%,0 14px)}
.stApp :is(.stButton,.stDownloadButton) button:after{content:"";position:absolute;inset:2px;z-index:-1;background:#170936;
 clip-path:polygon(13px 0,100% 0,100% calc(100% - 13px),calc(100% - 13px) 100%,0 100%,0 13px)}
.stApp :is(.stButton,.stDownloadButton) button:hover:after{background:#2E1065}
.stApp :is(.stButton,.stDownloadButton) button:focus-visible{outline:2px solid #FFF;outline-offset:-6px}
.stApp :is(.stButton,.stDownloadButton) button:disabled{animation-duration:8s;cursor:not-allowed}
.stApp .stDownloadButton button:not(:disabled):after{background:#3B1785}
@keyframes garis{to{background-position:200% 0}}
/* ikon bantuan (?) dan tombol lipat sidebar */
[data-testid="stTooltipIcon"] svg{color:#C4B5FD!important;stroke:#C4B5FD!important;opacity:1!important}
[data-testid="stTooltipIcon"]:hover svg{color:#22D3EE!important;stroke:#22D3EE!important}
[data-testid="stSidebarCollapseButton"],[data-testid="stExpandSidebarButton"]{visibility:visible!important;opacity:1!important}
[data-testid="stSidebarCollapseButton"] *,[data-testid="stExpandSidebarButton"] *{color:#C4B5FD!important}
/* teks sumber, tombol jempol, bar kemiripan, dan garis kotak */
[data-testid="stText"],[data-testid="stText"] *{color:#E9E4FF!important;opacity:1!important}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] *{color:#C4B5FD!important;opacity:1!important}
[data-testid="stFeedback"] button,[data-testid="stFeedback"] button *,
[data-testid="stElementContainer"][class*="st-key-fb"] button,[data-testid="stElementContainer"][class*="st-key-fb"] button *{color:#C4B5FD!important;opacity:1!important}
[data-testid="stExpander"] details{border-color:#4C2889!important}
[data-testid="stExpander"] summary{background:#1B0C40!important}
[data-testid="stExpander"] summary *{color:#F5F3FF!important}
[data-testid="stProgressBarTrack"]{background:#2E1561!important}
[data-testid="stProgressBarTrack"]>div{background:#8B5CF6!important}
[data-testid="stTooltipHoverTarget"] *{color:#C4B5FD!important;opacity:1!important}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}.geo{display:none}}
@media(max-width:600px){.chip{display:none}}
"""
HERO_ICON = quote(
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 96' fill='none' stroke-linecap='round' stroke-linejoin='round'>"
    "<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop stop-color='#22D3EE'/>"
    "<stop offset='.5' stop-color='#7C3AED'/><stop offset='1' stop-color='#E879F9'/></linearGradient></defs>"
    "<path d='M48 4L86 26V70L48 92L10 70V26Z' fill='url(#g)' stroke='#fff' stroke-width='3'/>"
    "<path d='M48 15L77 32V64L48 81L19 64V32Z' fill='#14062F'/>"
    "<path d='M30 36h36v23H30zM24 66h48' stroke='#fff' stroke-width='3'/>"
    "<path d='M34 48h7l4-7 6 14 4-7h7' stroke='#22D3EE' stroke-width='3'/></svg>")
st.html(f"<style>{CSS.replace('ICON', HERO_ICON)}</style>")
st.html('<div class="hero"><div><h1>LaptopCare AI</h1><p>Ceritakan masalah laptopmu. '
        'Jawaban disertai halaman sumber dari dokumen rujukan.</p></div><div class="chip"></div></div>')

# tiap ular: (posisi atas, lama melintas, posisi awal, ukuran kepala, ketebalan warna)
ULAR = [(18, 20, 14, 40, .55), (55, 26, 25, 32, .4), (82, 17, 10, 36, .5)]
st.html('<div class="geo">' + "".join(
    f'<b style="--y:{y}%;--t:{t}s;--d:-{awal - n * t / 55:.2f}s">'
    f'<i style="--s:{s - n * 1.6:.0f}px;--o:{.95 if n == 0 else o};--d:-{awal - n * t / 55:.2f}s"></i></b>'
    for y, t, awal, s, o in ULAR for n in range(14)) + '</div>')

AVATAR = {"user": ":material/person:", "assistant": ":material/memory:"}
MENU_ICON = {"Konsultasi": "forum", "Diagnosis cepat": "troubleshoot", "Perawatan": "build_circle"}
SYMPTOM_ICON = {"Cepat panas": "device_thermostat", "Tidak mau menyala": "power_off",
                "Layar biru": "desktop_windows", "Lambat": "hourglass_top", "Baterai boros": "battery_alert",
                "Baterai kembung": "battery_error", "Kena cairan": "water_drop"}

state = st.session_state
messages = state.setdefault("messages", [])
DANGER = ("kembung", "menggembung", "terbakar", "asap", "tumpah", "kena air", "percikan")
SAFETY = ("Utamakan keselamatan: matikan laptop, cabut charger bila aman, jangan tekan baterai, "
          "dan bawa ke teknisi.")
CARE = ["Bersihkan lubang ventilasi dari debu", "Pakai di alas keras, bukan kasur atau bantal",
        "Perbarui sistem operasi dan driver", "Cadangkan data penting",
        "Periksa apakah baterai atau casing menggembung", "Sisakan ruang kosong di penyimpanan"]
for n in range(len(CARE)):  # jaga centang saat pindah menu
    state[f"care{n}"] = state.get(f"care{n}", False)

def send(text):
    state.pending = text
    state.menu = "Konsultasi"

def report():
    out = [f"# Laporan konsultasi LaptopCare AI\n{datetime.now():%d-%m-%Y %H:%M}"]
    for m in messages:
        out.append(f"## {'Pertanyaan' if m['role'] == 'user' else 'Jawaban'}\n{m['content']}")
        if m.get("sources"):
            out.append("Sumber:\n" + "\n".join(
                f"- [{n}] {h['file']}, halaman {h['page']}" for n, h in enumerate(m["sources"], 1)))
    return "\n\n".join(out)

def save_feedback(i):
    score = state[f"fb{i}"]
    if score is None:
        return
    new = not Path("feedback.csv").exists()
    with open("feedback.csv", "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["waktu", "pertanyaan", "jawaban", "suka"])
        w.writerow([datetime.now().isoformat(timespec="seconds"),
                    messages[i - 1]["content"], messages[i]["content"], score])

with st.sidebar:
    st.header("Pengaturan")
    brand = st.selectbox("Merek laptop", ["Semua", "Lenovo", "Dell", "HP", "ASUS", "Acer"],
                         on_change=messages.clear, help="Mengganti merek memulai percakapan baru.")
    level = st.segmented_control("Gaya jawaban", ["Pemula", "Teknisi"], default="Pemula") or "Pemula"
    st.metric("Pertanyaan di sesi ini", len(messages) // 2)
    st.download_button("Unduh laporan", report(), "laporan-konsultasi.md", icon=":material/download:",
                       disabled=not messages, width="stretch")
    st.button("Mulai percakapan baru", on_click=messages.clear, width="stretch",
              icon=":material/add_comment:")
    with st.expander("Dokumen rujukan"):
        for f in sorted(Path("data").glob("*.pdf")):
            st.caption(f.name)

state.setdefault("menu", "Konsultasi")
menu = st.segmented_control("Menu", list(MENU_ICON), key="menu", label_visibility="collapsed",
                            format_func=lambda x: f":material/{MENU_ICON[x]}: {x}") or "Konsultasi"
st.chat_input("Tulis keluhan atau pertanyaanmu", max_chars=1000, key="typed",
              on_submit=lambda: send(state.typed))

if menu == "Diagnosis cepat":
    st.html('<p>Pilih satu gejala, lalu tekan tombol diagnosis.</p>')
    st.subheader("Apa yang terjadi?")
    symptom = st.pills("Gejala", list(SYMPTOM_ICON),
                       format_func=lambda x: f":material/{SYMPTOM_ICON[x]}: {x}")
    when = st.selectbox("Kapan muncul?", ["Saat dinyalakan", "Saat dipakai berat",
                                          "Saat diisi daya", "Terus-menerus", "Kadang-kadang"])
    note = st.text_input("Catatan tambahan (opsional)", max_chars=300)
    st.button("Diagnosis sekarang", type="primary", icon=":material/search_insights:",
              disabled=not symptom, on_click=send,
              args=(f"Laptop saya bermasalah: {symptom}. Muncul: {when.lower()}. {note} "
                    "Apa kemungkinan penyebab dan langkah pemeriksaannya?",))
elif menu == "Perawatan":
    st.subheader("Cek perawatan laptop")
    bar = st.empty()
    done = sum([st.checkbox(item, key=f"care{n}") for n, item in enumerate(CARE)])
    bar.progress(done / len(CARE), text=f"{done} dari {len(CARE)} selesai")
    if done == len(CARE):
        st.success("Semua langkah perawatan sudah selesai.", icon="🎉")
    st.button("Tanya cara merawat laptop", icon=":material/health_and_safety:", on_click=send,
              args=("Bagaimana cara merawat laptop dan baterainya?",))
else:
    for i, m in enumerate(messages):
        with st.chat_message(m["role"], avatar=AVATAR[m["role"]]):
            st.markdown(m["content"])
            if m.get("danger"):
                st.warning(SAFETY)
            if m["role"] == "assistant":
                st.caption(f"{m['seconds']:.1f} detik, {len(m['sources'])} potongan sumber")
                if m["sources"]:
                    with st.expander("Lihat sumber"):
                        for n, h in enumerate(m["sources"], 1):
                            score = max(0.0, min(1.0, 1 - h["dist"]))
                            st.markdown(f"**[{n}] {h['file']}, halaman {h['page']}**")
                            st.progress(score, text=f"Kemiripan {score:.2f}")
                            st.text(h["text"][:400])
                st.feedback("thumbs", key=f"fb{i}", on_change=save_feedback, args=(i,))

    q = state.pop("pending", None)
    if messages and not q:
        follow = [("Jelaskan lebih sederhana", "lightbulb"), ("Apa langkah berikutnya?", "checklist"),
                  ("Kapan harus ke teknisi?", "engineering")]
        for col, (text, icon) in zip(st.columns(3), follow):
            col.button(text, on_click=send, args=(text,), width="stretch", icon=f":material/{icon}:")
    elif not q:
        st.subheader("Mulai dari sini")
        cols = st.container(key="mulai").columns(2)
        examples = [("Spesifikasi laptop untuk pemrograman?", "code"),
                    ("Laptop saya cepat panas, kenapa?", "device_thermostat"),
                    ("Layar biru saat buka banyak aplikasi", "desktop_windows"),
                    ("Baterai laptop saya kembung", "battery_error")]
        for n, (ex, icon) in enumerate(examples):
            cols[n % 2].button(ex, on_click=send, args=(ex,), width="stretch", icon=f":material/{icon}:")
    if q:
        st.chat_message("user", avatar=AVATAR["user"]).markdown(q)
        danger = any(w in q.lower() for w in DANGER)
        if danger:
            st.warning(SAFETY)
        try:
            start = time.time()
            loading = st.empty()
            loading.html('<div class="dots"><i></i><i></i><i></i>Menelusuri manual...</div>')
            answer, sources = ask(q, messages, None if brand == "Semua" else brand.lower(), level)
            messages.extend([{"role": "user", "content": q},
                             {"role": "assistant", "content": answer, "sources": sources,
                              "seconds": time.time() - start, "danger": danger}])
            st.rerun()
        except Exception as e:
            print(e)
            loading.empty()
            st.error("Gagal menjawab. Periksa GEMINI_API_KEY, koneksi, atau kuota, lalu coba lagi.")
