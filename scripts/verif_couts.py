"""Vérification coûts sur le top 10 : prix usine relevés (WebSearch, indicatifs) -> coût livré estimé -> prix de vente minimal viable.
H5 : coût livré UE (transport, droits, TVA import non récupérable en franchise, marge agent/entrepôt UE) = prix usine x 1,6 à x 2,0. HYPOTHÈSE, à remplacer par devis.
H6 : 1 $ = 0,90 € ; 1 CN¥ = 0,12 €. Approximations, à revérifier le jour du devis.
Prix minimal viable (15 % net) : P_min = (L + 0,25 + CPA) / (1 - 0,193 - 0,15), CPA = max(CPC,0,20)/CR."""
import csv
USD, CNY = 0.90, 0.12
# produit, fob_bas, fob_haut, devise, cpc, source courte
L = [("détecteur de métaux", 120, 200, "CNY", 0.27, "Yiwugo MD-4030/GTX-5030 EXW"),
     ("extracteur de jus", 23, 49, "USD", 0.23, "Made-in-China / Alibaba FOB, MOQ 300-500"),
     ("dashcam (entrée de gamme)", 29, 50, "USD", 0.15, "Alibaba 4K avant+arrière"),
     ("intercom moto (paire)", 24, 52, "USD", 0.14, "Alibaba Y80/V6Plus x2 unités"),
     ("jumelles 10x42", 160, 185, "CNY", 0.31, "Yiwugo BAK4 (100 pcs / 1 pc)"),
     ("longue vue 20-60x80", 550, 800, "CNY", 0.29, "Yiwugo (50 pcs / 1 pc)"),
     ("mini pc N100", 86, 165, "USD", 0.35, "Alibaba MOQ 100 / petit MOQ"),
     ("visiophone 7\"", 79, 97, "USD", 0.25, "Alibaba filaire 79-88 / sans fil 97 (10-99 pcs)"),
     ("babyphone 5\"", 415, 435, "CNY", 0.21, "Yiwugo (1 seule annonce)")]
out = []
for p, lo, hi, cur, cpc, src in L:
    fx = USD if cur == "USD" else CNY
    fe = (lo*fx, hi*fx); land = (fe[0]*1.6, fe[1]*2.0)
    r = {"produit": p, "prix_usine_eur": f"{fe[0]:.0f}-{fe[1]:.0f}", "cout_livre_est_eur(H5)": f"{land[0]:.0f}-{land[1]:.0f}", "source": src}
    for cr in (0.01, 0.005):
        cpa = max(cpc, 0.20)/cr
        r[f"P_min_cr{cr:.1%}"] = f"{(land[0]+0.25+cpa)/0.657:.0f}-{(land[1]+0.25+cpa)/0.657:.0f}"
    out.append(r)
w = csv.DictWriter(open("data/verif_couts.csv", "w", encoding="utf-8", newline=""), fieldnames=list(out[0]), delimiter=";")
w.writeheader(); w.writerows(out)
for r in out: print(" | ".join(r.values()))
