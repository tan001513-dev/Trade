"""Score transparent du top 20. Les 4 critères mesurés viennent de Semrush (FR, 2026-12-17).
prix_fit et risque sont des ESTIMATIONS (connaissance générale), à confirmer par le relevé Shopping."""
import csv, sys
def palier(x, seuils):  # seuils décroissants -> note 5..1
    for note, s in zip((5,4,3,2), seuils):
        if x >= s: return note
    return 1
POIDS = {"demande":20, "cpc":10, "stabilite":15, "accessibilite":20, "prix":20, "risque":15}
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter=";"))
out = []
for r in rows:
    t = [float(x) for x in r["trend12"].split(",")]
    stab = min(t)/max(t)
    n = {
      "demande": palier(int(r["volume"]), (30000,15000,7000,3500)),
      "cpc": palier(-float(r["cpc_usd"]), (-0.25,-0.35,-0.50,-0.80)),
      "stabilite": palier(stab, (0.5,0.4,0.3,0.2)),
      "accessibilite": palier(int(r["nb_specialistes_top10"]), (5,4,3,2)),
      "prix": int(r["prix_fit"]),
      "risque": int(r["risque"]),
    }
    score = sum(n[k]*POIDS[k] for k in POIDS)/5  # sur 100
    out.append((score, r, stab, n))
out.sort(key=lambda x: -x[0])
w = csv.writer(open(sys.argv[2], "w", encoding="utf-8", newline=""), delimiter=";")
w.writerow(["rang","produit","score_100","volume","cpc_usd","stabilite","specialistes_top10","prix_estime","n_demande","n_cpc","n_stab","n_access","n_prix(est.)","n_risque(est.)","risque_principal"])
for i,(s,r,st,n) in enumerate(out,1):
    w.writerow([i,r["produit"],f"{s:.0f}",r["volume"],r["cpc_usd"],f"{st:.0%}",r["nb_specialistes_top10"],r["prix_estime"],n["demande"],n["cpc"],n["stabilite"],n["accessibilite"],n["prix"],n["risque"],r["note_risque"]])
    print(f"{i:2} {s:5.0f} {r['produit']:30} vol={r['volume']:>6} cpc={r['cpc_usd']:>5} stab={st:4.0%} spec={r['nb_specialistes_top10']} prix={r['prix_estime']}")
