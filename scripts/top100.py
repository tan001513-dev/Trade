"""TOP 100 : filtres éliminatoires + modèle économique + score.
Données mesurées : Semrush FR (volume, CPC Search $, tendance 12 mois, top 10 organique).
Estimations (marquées) : prix de vente habituel, volume du colis, installation, marque dominante, risque.
Hypothèses économiques : H1 CPC Shopping ≈ CPC Search (plancher 0,20) et 1 $ ≈ 1 € ; H2 taux de conversion 1 % (pessimiste : 0,5 %) ;
H3 frais de paiement 1,9 % + 0,25 €, cotisations 12,4 %, provision retours 5 % ; H4 cible = marge nette ≥ 15 % du prix après pub."""
import csv, glob, sys
D = "data/"
sem = {}
for f in sorted(glob.glob(D+"semrush/phrase_these_lot*.csv")):
    for r in csv.DictReader(open(f, encoding="utf-8"), delimiter=";"): sem[r["keyword"]] = r
est = {r["keyword"]: r for r in csv.DictReader(open(D+"estimations_produits.csv", encoding="utf-8"), delimiter=";")}
spec = {}
for r in csv.DictReader(open(D+"top20_entrees.csv", encoding="utf-8"), delimiter=";"):
    spec[r["mot_cle"]] = int(r["nb_specialistes_top10"])
try:
    for r in csv.DictReader(open(D+"accessibilite_extra.csv", encoding="utf-8"), delimiter=";"):
        spec[r["keyword"]] = int(r["nb_specialistes_top10"])
except FileNotFoundError: pass

def palier(x, s):
    for n, v in zip((5,4,3,2), s):
        if x >= v: return n
    return 1
FRAIS = 0.019 + 0.124 + 0.05
def eco(P, cpc, cr):
    cpa = max(cpc, 0.20) / cr
    cmax = P*(1-FRAIS) - 0.25 - cpa          # coût livré max pour être à l'équilibre
    ccible = cmax - 0.15*P                    # coût livré max pour 15 % net
    return cpa, cmax, ccible
rows, excl = [], []
for k, s in sem.items():
    e = est[k]; vol = int(s["volume"]); cpc = float(s["cpc_usd"])
    t = [float(x) for x in s["trend"].split(",")]; stab = min(t)/max(t) if max(t) else 0
    pb, ph = int(e["prix_bas"]), int(e["prix_haut"])
    raison = None
    if vol < 1000: raison = "demande < 1 000/mois"
    elif ph < 90: raison = f"panier trop bas ({pb}-{ph} €)"
    elif pb > 300: raison = f"panier trop haut ({pb}-{ph} €)"
    elif e["volumineux"] == "1": raison = "colis volumineux/lourd"
    elif e["installation"] == "1": raison = "installation requise"
    elif stab < 0.10: raison = f"ultra saisonnier (stabilité {stab:.0%})"
    elif "INTENTION LOGICIELLE" in e["note"]: raison = "intention non-produit (top 10 = applications)"
    elif "B2B" in e["note"]: raison = "marché B2B"
    if raison: excl.append((k, vol, raison)); continue
    P = (max(pb, 80) + min(ph, 300)) / 2
    cpa, cmax, cc = eco(P, cpc, 0.01)
    cpa_p, _, cc_p = eco(P, cpc, 0.005)
    ratio = cc / P
    risque = int(e["risque"]) - (1 if e["marque_dominante"] == "1" else 0)
    acc = spec.get(k)
    n = {"demande": palier(vol, (30000,15000,7000,3500)),
         "stabilite": palier(stab, (0.5,0.4,0.3,0.2)),
         "economie": palier(ratio, (0.50,0.42,0.34,0.26)),
         "acces": palier(acc, (5,4,3,2)) if acc is not None else 3,
         "risque": max(1, risque)}
    W = {"demande":20, "stabilite":15, "economie":30, "acces":15, "risque":20}
    score = sum(n[x]*W[x] for x in W) / 5
    rows.append(dict(kw=k, score=score, vol=vol, cpc=cpc, stab=stab, P=P, cpa=cpa, cpa_p=cpa_p, cmax=cmax, cc=cc, cc_p=cc_p,
                     ratio=ratio, acc=acc, n=n, note=e["note"], marque=e["marque_dominante"]))
rows.sort(key=lambda r: (-r["score"], -r["vol"]))
with open(D+"top100_scores.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["rang","mot_cle","score","volume","cpc_usd","stabilite","prix_cible_eur(est.)","cpa_est_cr1%","cpa_est_cr0.5%",
                "cout_livre_max_equilibre","cout_livre_max_15pc_net","cout_livre_max_15pc_net_cr0.5%","ratio_cout_cible/prix",
                "specialistes_top10(mesure)","n_demande","n_stab","n_eco","n_acces","n_risque(est.)","note"])
    for i, r in enumerate(rows, 1):
        w.writerow([i, r["kw"], f"{r['score']:.0f}", r["vol"], r["cpc"], f"{r['stab']:.0%}", f"{r['P']:.0f}", f"{r['cpa']:.0f}", f"{r['cpa_p']:.0f}",
                    f"{r['cmax']:.0f}", f"{r['cc']:.0f}", f"{r['cc_p']:.0f}", f"{r['ratio']:.0%}",
                    "" if r["acc"] is None else r["acc"], *r["n"].values(), r["note"]])
with open(D+"top100_exclus.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["mot_cle","volume","raison"])
    for x in sorted(excl, key=lambda x: -x[1]): w.writerow(x)
print("retenus", len(rows), "exclus", len(excl))
for i, r in enumerate(rows, 1):
    print(f"{i:3} {r['score']:4.0f} {r['kw'][:32]:32} vol={r['vol']:>6} P={r['P']:>4.0f} CPA={r['cpa']:>3.0f} Ccible={r['cc']:>4.0f} ({r['ratio']:.0%}) stab={r['stab']:.0%} acc={r['acc']}")
