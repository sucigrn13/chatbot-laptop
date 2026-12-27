import csv, time
from rag import ask

rows = list(csv.DictReader(open("skenario.csv", encoding="utf-8")))
for r in rows:
    t = time.time()
    answer, hits = ask(r["pertanyaan"])
    r.update(jawaban=answer, latensi_dtk=round(time.time() - t, 2),
             sumber="; ".join(f"{h['file']} hlm.{h['page']}" for h in hits),
             jarak_terdekat=round(hits[0]["dist"], 3) if hits else "", status="")
    print(r["no"], r["latensi_dtk"])
    time.sleep(5)
with open("hasil.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, rows[0].keys())
    w.writeheader()
    w.writerows(rows)
