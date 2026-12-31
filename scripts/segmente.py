"""Classe les mots-clés Semrush (top 25 par volume) par type d'intention, à partir de règles lexicales explicites."""
import csv, glob, os, re, sys

MARQUES_ENSEIGNES = r"decathlon|leroy|merlin|garrett|amazon|bosch|bosh|lidl|parkside|dewalt|brico|castorama|casto|makita|hilti|stanley|darty|boulanger|ecovacs|karcher|norauto|garmin|vantrue|osmo|fitcamx|botslab|sena|cardo|jbl|action|jolt|terraillon|theragun|compex|v1 pro"
RECHERCHE = r"avis|ufc|que choisir|60 millions|meilleur|comparatif"
LOCATION = r"location"
INFO = r"danger|comment |installation"
BRUIT = r"laser game|byd"

def classe(k):
    if re.search(BRUIT, k): return "hors_sujet"
    if re.search(LOCATION, k): return "location"
    if re.search(MARQUES_ENSEIGNES, k): return "marque_enseigne"
    if re.search(RECHERCHE, k): return "recherche_avis"
    if re.search(INFO, k): return "info"
    return "generique"

dossier = sys.argv[1]
out = []
for f in sorted(glob.glob(os.path.join(dossier, "*.csv"))):
    if "organic" in f: continue
    rows = list(csv.DictReader(open(f, encoding="utf-8"), delimiter=";"))
    tot = {}
    for r in rows:
        c = classe(r["keyword"]); tot[c] = tot.get(c, 0) + int(r["volume"])
    s = sum(tot.values())
    tete = int(rows[0]["volume"])
    gen_hors_tete = tot.get("generique", 0) - tete
    out.append((os.path.basename(f)[:-4], s, tete, gen_hors_tete, tot.get("marque_enseigne",0), tot.get("recherche_avis",0), tot.get("location",0)+tot.get("info",0)+tot.get("hors_sujet",0)))
print("produit;volume_top25;tete;generique_hors_tete;marque_enseigne;recherche_avis;location_info_bruit;part_marque_enseigne_hors_tete")
for p,s,t,g,m,ra,o in out:
    print(f"{p};{s};{t};{g};{m};{ra};{o};{m/(s-t):.0%}")
