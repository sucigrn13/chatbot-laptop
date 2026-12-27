import urllib.request
from pathlib import Path

L = "https://download.lenovo.com/"
D = "https://dl.dell.com/topicspdf/"
H = "https://kaas.hpcloud.hp.com/pdf-public/"
A = "https://dlcdnets.asus.com/pub/ASUS/nb/"
FILES = {
    "lenovo-thinkpad-t440.pdf": L + "pccbbs/mobiles_pdf/t440_hmm_en.pdf",
    "lenovo-thinkpad-t460.pdf": L + "pccbbs/mobiles_pdf/t460_hmm_en_sp40k04896.pdf",
    "lenovo-thinkpad-x1-carbon-5th.pdf": L + "pccbbs/mobiles_pdf/x1_carbon_5th_hmm_en.pdf",
    "lenovo-ideapad-flex15.pdf": L + "Consumer/mobiles_pub/flex_15iml_15iil_hmm_201908.pdf",
    "dell-latitude-3320.pdf": D + "latitude-13-3320-laptop_Owners-Manual_en-us.pdf",
    "dell-inspiron-14-5401.pdf": D + "inspiron-14-5401-laptop_Service-Manual_en-us.pdf",
    "hp-17-ai-pc.pdf": H + "pdf_11800173_en-US-1.pdf",
    "hp-omnibook-5-14.pdf": H + "pdf_13611563_en-US-1.pdf",
    "asus-ux391fa.pdf": A + "UX391FA/E14931_UX391FA_EM_WEB.pdf",
    "asus-q503ua.pdf": A + "Q503UA/0409_E10410_N543UA_Q503UA_B.pdf",
    # salinan di situs toko, bukan server resmi Acer
    "acer-aspire-3-14.pdf": "https://www.bhphotovideo.com/lit_files/1195746.pdf",
}
Path("data").mkdir(exist_ok=True)
for name, url in FILES.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=120).read()
        if not data.startswith(b"%PDF"):
            raise ValueError("bukan file PDF")
        Path("data", name).write_bytes(data)
        print("OK   ", name)
    except Exception as e:
        print("GAGAL", name, "- unduh manual:", url, e)
