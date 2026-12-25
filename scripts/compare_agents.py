"""Compare les devis des agents. Usage : python scripts/compare_agents.py devis.csv
Colonnes du CSV (séparateur ;) : agent;no;total_livre_eur;delai_jours;une_piece;prix_vente(facultatif)
Règle D-34 : coût livré max = (P x 0,657 - 0,25 - CPC/taux de vente) / 1,2."""
import csv, sys
CPC, TAUX = 0.22, 0.01
PRIX = {1:99.9,2:149.9,3:99.9,4:109.9,5:79.9,6:89.9,7:89.9,8:79.9,9:89.9,10:89.9,11:99.9,12:79.9,
        13:89.9,14:79.9,15:79.9,16:89.9,17:89.9,18:79.9,19:79.9,20:119.9,21:109.9,22:79.9}
num = lambda s: float(s.replace("€", "").replace(",", ".").strip())
cout_max = lambda p: (p * .657 - .25 - CPC / TAUX) / 1.2
gain = lambda p, c: p * .657 - .25 - CPC / TAUX - c
prix_mini = lambda c: (c * 1.2 + .25 + CPC / TAUX) / .657

def main(f):
    par = {}
    for l in csv.DictReader(open(f, encoding="utf-8-sig"), delimiter=";"):
        n = int(l["no"]); p = num(l["prix_vente"]) if l.get("prix_vente") else PRIX[n]
        manque = [k for k in ("total_livre_eur", "delai_jours", "une_piece") if not (l.get(k) or "").strip()]
        if "total_livre_eur" in manque:
            print(f"{l['agent']} n°{n} : prix manquant"); continue
        c = num(l["total_livre_eur"])
        ok = c <= cout_max(p) and (l["une_piece"] or "").lower().startswith(("y", "o"))
        par.setdefault(l["agent"], []).append((n, c, l["delai_jours"], ok))
        print(f"{l['agent']:<14} n°{n:<3} livré {c:6.2f} € | max {cout_max(p):6.2f} € | gain après pub {gain(p,c):6.2f} € | "
              f"prix mini {prix_mini(c):6.2f} € | {l['delai_jours'] or '?'} j | {'GARDER' if ok else 'NON'}"
              + (f" | manque : {', '.join(manque)}" if manque else ""))
    print()
    for a, v in sorted(par.items(), key=lambda x: -sum(y[3] for y in x[1])):
        print(f"{a} : {sum(y[3] for y in v)} horloges rentables sur {len(v)} prix reçus")

if __name__ == "__main__":
    main(sys.argv[1])
