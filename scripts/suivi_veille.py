"""Construit VEILLE-PRODUITS.xlsx et l'enrichit à chaque veille.

Usage : python3 scripts/suivi_veille.py
1. Lit les résultats Brandsearch de la session et complète data/suivi/boutiques.csv et produits.csv
   (nouvelle ligne = statut « À classer », ligne connue = chiffres mis à jour, classement gardé).
2. Reconstruit le classeur depuis data/suivi/*.csv, data/semrush/*.csv et data/veille/*.json.
Classer les nouvelles lignes (famille, statut, remarque) dans les CSV, puis relancer. Ne pas éditer le xlsx.
"""
import csv, glob, json, os, re, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = f'{R}/data/suivi'
SESSION = os.path.expanduser('~/.claude/projects/-home-user-Trade/*.jsonl')
INTERDITES = {'Fashion', 'Beauty & Skincare', 'Health & Supplements', 'Food & Drink', 'Jewelry'}
CB = ['boutique','famille','statut','remarque','premiere_vue','derniere_vue','visites_1re','visites','croissance_90j',
      'google_payant','annonces_google','pubs_meta','prix_moyen','devise','produits','creee','lien']
CP = ['id','produit','boutique','statut','remarque','premiere_vue','derniere_vue','prix_usd','prix_median_usd','vendeurs',
      'pubs_actives','pubs_30j','etape','lien']

def lire(n):
    p = f'{S}/{n}.csv'
    return list(csv.DictReader(open(p, encoding='utf-8'), delimiter=';')) if os.path.exists(p) else []

def ecrire(n, cols, rows):
    with open(f'{S}/{n}.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, cols, delimiter=';'); w.writeheader(); w.writerows(rows)

def session():
    """Toutes les lignes boutiques et produits renvoyées par Brandsearch, dans l'ordre des appels."""
    for f in sorted(glob.glob(SESSION), key=os.path.getmtime):
        for l in open(f, encoding='utf-8'):
            if 'dashboard_url' not in l: continue
            try: o = json.loads(l)
            except ValueError: continue
            c = (o.get('message') or {}).get('content')
            for x in c if isinstance(c, list) else []:
                if not isinstance(x, dict) or x.get('type') != 'tool_result': continue
                y = x.get('content')
                for t in [y] if isinstance(y, str) else [z.get('text', '') for z in y or [] if isinstance(z, dict)]:
                    try: d = json.loads(t)
                    except (ValueError, TypeError): continue
                    if not isinstance(d, dict): continue
                    rows = [r for k in ('data', 'found') if isinstance(d.get(k), list) for r in d[k]]
                    for r in rows:
                        if isinstance(r, dict) and 'id' in r: yield o.get('timestamp', '')[:10], r

def fusion():
    ecart = {r['id'] for r in lire('exclus')}
    B = {r['boutique']: r for r in lire('boutiques')}; P = {r['id']: r for r in lire('produits')}
    nb = np = 0
    for jour, r in session():
        i = r['id']
        if r.get('niche') in INTERDITES or i in ecart or r.get('brand_id') in ecart: continue
        if 'monthly_visits' in r:
            if i not in B:
                nb += 1
                B[i] = dict.fromkeys(CB, ''); B[i].update(boutique=i, statut='À classer', remarque=(r.get('title') or '')[:80],
                                                         premiere_vue=jour, visites_1re=r['monthly_visits'])
            b = B[i]
            if jour < (b['derniere_vue'] or ''): continue
            b['derniere_vue'] = jour
            for k, v in dict(visites=r['monthly_visits'], croissance_90j=r.get('growth_90d'), annonces_google=r.get('google_ads_total'),
                             google_payant=(r.get('traffic_sources') or {}).get('search_paid'), pubs_meta=r.get('last_meta_active_count'),
                             prix_moyen=r.get('avg_price') or None, devise=r.get('currency_code'), produits=r.get('product_count'),
                             creee=(r.get('created_at') or '')[:7] or None, lien=r.get('dashboard_url')).items():
                if v is not None: b[k] = v
        elif isinstance(r.get('market'), dict) and isinstance(r.get('ads'), dict):
            if i not in P:
                np += 1
                P[i] = dict.fromkeys(CP, ''); P[i].update(id=i, produit=(r.get('title') or '')[:80], boutique=r.get('brand_id'),
                                                         statut='À classer', premiere_vue=jour)
            p, m = P[i], r['market']
            if jour < (p['derniere_vue'] or ''): continue
            p.update(derniere_vue=jour, prix_usd=r.get('price_usd'), prix_median_usd=m.get('price_median_usd'), vendeurs=m.get('sellers'),
                     pubs_actives=r['ads'].get('active'), pubs_30j=r['ads'].get('last_30d'), etape=m.get('lifecycle_stage'), lien=r.get('dashboard_url'))
    ecrire('boutiques', CB, B.values()); ecrire('produits', CP, P.values())
    print(f'{nb} boutique(s) et {np} produit(s) ajoutés')

# ---------- classeur ----------
BRUN, CLAIR, JAUNE = '4B3225', 'F6EDE4', 'FFF2CC'
F = lambda **k: Font(name='Arial', size=k.pop('size', 10), **k)
fin = Side(style='thin', color='E3D5C8')

def n(v):
    try: return float(v) if '.' in str(v) else int(v)
    except (ValueError, TypeError): return v if v not in ('', None) else None

def feuille(wb, nom, titre, note, cols, rows, formats=None, liens=None):
    """cols = [(en-tête, largeur)] ; ligne 4 = en-têtes ; données dès la ligne 5."""
    ws = wb.create_sheet(nom); ws.sheet_view.showGridLines = False
    ws['A1'] = titre; ws['A1'].font = F(size=15, bold=True, color=BRUN)
    ws['A2'] = note; ws['A2'].font = F(italic=True, color='6A4531')
    for j, (h, w) in enumerate(cols, 1):
        c = ws.cell(4, j, h); c.font = F(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor=BRUN)
        c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center'); ws.column_dimensions[L(j)].width = w
    ws.row_dimensions[4].height = 44
    for i, r in enumerate(rows, 5):
        for j, v in enumerate(r, 1):
            c = ws.cell(i, j, v); c.font = F(); c.border = Border(bottom=fin)
            long = cols[j-1][1] >= 26
            c.alignment = Alignment(wrap_text=long, vertical='center', indent=1, horizontal='left' if isinstance(v, str) and (not v.startswith('=') or long) else 'right')
            if formats and j in formats: c.number_format = formats[j]
        if liens and liens[i-5]:
            c = ws.cell(i, 1); c.hyperlink = liens[i-5]; c.font = F(color='0563C1', underline='single')
    fin_l = max(5, len(rows) + 4)
    ws.auto_filter.ref = f'A4:{L(len(cols))}{fin_l}'; ws.freeze_panes = 'B5'
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = '4:4'
    return ws, fin_l

def couleur(ws, plage, cel, regles):
    for mot, fond in regles:
        ws.conditional_formatting.add(plage, FormulaRule(formula=[f'LEFT({cel},{len(mot)})="{mot}"'], fill=PatternFill('solid', bgColor=fond)))

VERT, ROUGE, GRIS, ORANGE = 'D9EAD3', 'F4CCCC', 'E7E6E6', 'FCE5CD'
STATUTS = [('À suivre', VERT), ('Concurrent', 'DDEBF7'), ('Écart', GRIS), ('À classer', ORANGE)]

def mots():
    M = {}
    for f in sorted(glob.glob(f'{R}/data/semrush/*.csv')):
        b = os.path.basename(f)
        if 'organic' in b or 'fullsearch' in b: continue
        t = open(f, encoding='utf-8-sig').read().splitlines(); d = ';' if ';' in t[0] else ','
        dev = 'EUR' if 'eur' in t[0] else 'USD'; date = (re.search(r'20\d\d-\d\d-\d\d', b) or ['2026-12-17'])[0]
        for x in list(csv.reader(t, delimiter=d))[1:]:
            try: v = int(x[1]); c = float(x[2])
            except (ValueError, IndexError): continue
            if x[0] not in M or date >= M[x[0]][4]: M[x[0]] = (x[0], v, c or None, dev, date)
    return sorted(M.values(), key=lambda r: -r[1])

def classeur():
    wb = Workbook(); a = wb.active; a.title = 'Accueil'; a.sheet_view.showGridLines = False
    B, P, N = lire('boutiques'), lire('produits'), lire('niches'); K = mots()
    releves = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(f'{R}/data/veille/20*.json'))]
    derniere = max([r['derniere_vue'] for r in B] + [r['date'] for r in releves])

    # Classements : points écrits noir sur blanc dans la note de chaque feuille
    def palier(v, *s): return 0 if v is None else sum(v >= x for x in s)
    def google(r): return None if r['google_payant'] == '' or r['visites'] == '' else n(r['visites']) * n(r['google_payant']) / 100
    def points(r):
        c, px, nb = n(r['croissance_90j']), n(r['prix_moyen']), n(r['produits'])
        return [palier(google(r), 1000, 2000, 5000, 10000), 0 if c is None or c <= 0 else 1 if c == 100 else 1 + palier(c, 150),
                0 if px is None or r['devise'] not in ('EUR', '') else 2 if 60 <= px <= 250 else 1 if 40 <= px <= 600 else 0, 0 if not nb else 2 if nb <= 30 else 1 if nb <= 150 else 0]
    top = sorted((r for r in B if r['statut'] in ('À suivre', 'Concurrent') and google(r) and not r['boutique'].endswith('.de')), key=lambda r: (-sum(points(r)), -google(r)))[:20]
    rows = [[f'=RANK(L{i},L$5:L${len(top)+4})', r['boutique'], r['famille'], n(r['visites']), n(r['google_payant'])/100, f'=ROUND(D{i}*E{i},0)', n(r['prix_moyen']), *points(r), f'=SUM(H{i}:K{i})', r['remarque'], r['derniere_vue']] for i, r in enumerate(top, 5)]
    ws, f = feuille(wb, 'Top boutiques', 'Classement des 20 meilleures boutiques', 'Sur 10. Visites Google payantes : 1 à 4 points (dès 1 000, 2 000, 5 000, 10 000). Hausse 90 jours : 2 dès 150 %, sinon 1. Prix moyen 60 à 250 € : 2. 30 produits ou moins : 2, 150 ou moins : 1.',
        [('Rang',7),('Boutique',28),('Ce qu\'elle vend',30),('Visites par mois',11),('Part Google payant',11),('Visites Google payantes',12),('Prix moyen',10),('Points visites',10),('Points hausse',10),('Points prix',10),('Points taille',10),('Note sur 10',10),('Remarque',50),('Dernière mesure',12)],
        rows, {4:'#,##0',5:'0%',6:'#,##0',7:'#,##0.00'})
    for i, r in enumerate(top, 5): ws.cell(i, 2).hyperlink = r['lien']; ws.cell(i, 2).font = F(color='0563C1', underline='single')

    Q = lire('classement_produits'); V = {k: (v, c/1.08 if c and d == 'USD' else c) for k, v, c, d, _ in K}; liens = {r['boutique']: r['lien'] for r in B}
    def pp(r):
        v, c = V.get(r['mot_cle'], (None, None)); px, co = n(r['prix_eur']), n(r['cout_livre_eur'])
        mx = None if c is None else round((px*.657 - .25 - c/.01) / 1.2, 1)
        return v, c, mx, [palier(v, 2000, 5000, 10000), 0 if mx is None or (co and co > mx) else palier(mx, 15, 25, 40), 0 if co is None or mx is None or co > mx else 1, 2 if n(r['rang_vente']) <= 3 else 1, n(r['risque_points'])]
    Q.sort(key=lambda r: (-sum(pp(r)[3]), -(pp(r)[2] or 0)))
    rows = []
    for i, r in enumerate(Q, 5):
        v, c, mx, pt = pp(r)
        rows.append([f'=RANK(O{i},O$5:O${len(Q)+4})', r['produit'], r['boutique'], n(r['rang_vente']), n(r['prix_eur']), r['mot_cle'], v, c,
            f'=IF(H{i}="","",ROUND((E{i}*Accueil!$C$9-Accueil!$C$10-H{i}/Accueil!$C$8)/Accueil!$C$11,1))', n(r['cout_livre_eur']), *([pt[0], pt[1], pt[2], pt[3] + pt[4]]), f'=SUM(K{i}:N{i})',
            'Demande inconnue' if v is None else 'Demande sous 10 000' if v < 10000 else 'Coût usine inconnu' if n(r['cout_livre_eur']) is None else 'Passe, sur le papier' if mx and n(r['cout_livre_eur']) <= mx else 'Marge trop faible', r['risque'].strip(), r['date']])
    ws, f = feuille(wb, 'Top produits', 'Classement des meilleurs produits pour Google', 'Sur 10. Demande : 3 dès 10 000, 2 dès 5 000, 1 dès 2 000. Marge possible : 3 si le coût maximum dépasse 40 €, 2 dès 25 €, 1 dès 15 €. Coût usine connu et bon : 1. Vente et risque : 3 au plus. Une donnée inconnue vaut 0.',
        [('Rang',7),('Produit',42),('Vu chez',25),('Rang dans ses ventes',10),('Prix de vente (€)',11),('Mot cherché',27),('Recherches par mois',12),('Clic (€)',9),('Coût livré maximum (€)',12),('Coût livré estimé (€)',12),
         ('Points demande',10),('Points marge',10),('Points coût connu',10),('Points vente et risque',11),('Note sur 10',10),('Ce qui manque',24),('Risque',50),('Date',12)],
        rows, {5:'0.00',7:'#,##0',8:'0.00',9:'0.00',10:'0.00'})
    for i, r in enumerate(Q, 5):
        if liens.get(r['boutique']): ws.cell(i, 3).hyperlink = liens[r['boutique']]; ws.cell(i, 3).font = F(color='0563C1', underline='single')
    global CLASSEMENT
    CLASSEMENT = [('PRODUITS', [(sum(pp(r)[3]), r['produit'], r['boutique'], r['prix_eur'], *pp(r)[:3]) for r in Q]), ('BOUTIQUES', [(sum(points(r)), r['boutique'], r['famille'], round(google(r)), r['croissance_90j'], r['prix_moyen'], r['produits'], r['lien']) for r in top])]
    json.dump({'date': derniere, 'produits': [[r['produit'], sum(pp(r)[3])] for r in Q], 'boutiques': [[r['boutique'], sum(points(r))] for r in top]},
              open(f'{S}/classements/{derniere}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    # Grandes niches
    rows = [[i-4, r['niche'], r['avis'], f"=SUMIF('Choix de niches'!$M$5:$M$500,B{i},'Choix de niches'!$G$5:$G$500)",
             f"=IF(D{i}=0,\"\",SUMPRODUCT(('Choix de niches'!$M$5:$M$500=B{i})*1,'Choix de niches'!$G$5:$G$500,'Choix de niches'!$H$5:$H$500)/D{i})",
             ', '.join(x['niche'] for x in lire('choix_niches') if x['grande_niche'] == r['niche']), r['pour'], r['contre'], r['choix'] or None, n(r['montent']), n(r['boutiques_fr']), f'=IF(K{i}="","",J{i}/K{i})'] for i, r in enumerate(lire('grandes_niches'), 5)]
    ws, f = feuille(wb, 'Grandes niches', 'Les grandes niches', 'Recherches : somme des mots mesurés sur Semrush, pas le total de la niche. Compare avec prudence. L\'avis est mon jugement.',
        [('N°',6),('Grande niche',28),('Avis',14),('Recherches par mois mesurées',14),('Clic moyen (€)',10),('Sous-niches',50),('Pour',42),('Contre',42),('Ton choix',14),('Boutiques qui montent avec Google',14),('Boutiques françaises vues',13),('Part qui monte',10)], rows, {4:'#,##0',5:'0.00',11:'#,##0',12:'0.0%'})
    couleur(ws, f'C5:C{f}', 'C5', [('1', VERT), ('2', VERT), ('3', ORANGE), ('4', ROUGE), ('5', ROUGE)])
    dv = DataValidation(type='list', formula1='"Garder,Écarter"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'I5:I{f}')
    for i in range(5, f+1): ws.cell(i, 9).fill = PatternFill('solid', fgColor=JAUNE)

    # Choix de niches
    C = lire('choix_niches'); X = "'Recherches Google'!"; rows = []
    for i, r in enumerate(C, 5):
        v = [f"SUMIF({X}$A$5:$A$5000,{c}{i},{X}$B$5:$B$5000)" for c in 'DEF']
        k = [f"SUMIF({X}$A$5:$A$5000,{c}{i},{X}$E$5:$E$5000)" for c in 'DEF']
        rows.append([i-4, r['niche'], r['avis'], r['mot1'], r['mot2'] or None, r['mot3'] or None, '=' + '+'.join(v),
                     f'=IF(G{i}=0,"",(' + '+'.join(a+'*'+b for a, b in zip(v, k)) + f')/G{i})', r['prix'], r['pour'].strip(), r['contre'].strip(), r['choix'] or None, r['grande_niche']])
    ws, f = feuille(wb, 'Choix de niches', 'Les sous-niches, classées par grande niche', 'Recherches et clics : Semrush, 3 mots par niche seulement, donc la vraie demande est plus large. L\'avis est mon jugement, pas une mesure.',
        [('N°',6),('Niche',28),('Avis',14),('Mot 1',22),('Mot 2',22),('Mot 3',22),('Recherches par mois, 3 mots',14),('Clic moyen (€)',10),('Prix de vente vus',20),('Pour',42),('Contre',42),('Ton choix',14),('Grande niche',26)],
        rows, {7:'#,##0',8:'0.00'})
    couleur(ws, f'C5:C{f}', 'C5', [('1', VERT), ('2', VERT), ('3', ORANGE), ('4', ROUGE), ('5', ROUGE)])
    dv = DataValidation(type='list', formula1='"Garder,Écarter"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'L5:L{f}')
    for i in range(5, f+1): ws.cell(i, 12).fill = PatternFill('solid', fgColor=JAUNE)

    # Niches
    rows = []
    for i, r in enumerate(N, 5):
        rows.append([r['niche'], r['mot_cle'], n(r['volume']), n(r['clic_eur']), n(r['prix_eur']), n(r['cout_livre_eur']),
            f'=IF(OR(D{i}="",E{i}=""),"",ROUND((E{i}*Accueil!$C$9-Accueil!$C$10-D{i}/Accueil!$C$8)/Accueil!$C$11,1))',
            f'=IF(OR(D{i}="",E{i}="",F{i}=""),"",ROUND(E{i}*Accueil!$C$9-Accueil!$C$10-F{i}-D{i}/Accueil!$C$8,1))',
            f'=IF(AND(LEFT(L{i},5)="Écart",OR(E{i}="",F{i}="")),"Non : voir le risque",IF(OR(C{i}="",D{i}=""),"À vérifier : demande inconnue",IF(C{i}<Accueil!$C$7,"Non : demande trop faible",IF(E{i}="","À vérifier : prix inconnu",IF(F{i}="","À vérifier : coût inconnu",IF(F{i}<=G{i},"Oui, sur le papier","Non : marge trop faible"))))))',
            r['risque'], r['confiance'], r['statut'], r['source'], r['date']])
    ws, f = feuille(wb, 'Niches', 'Niches : demande, clic et marge', 'Une ligne par niche étudiée. Coût livré maximum et verdict se calculent avec les réglages de la feuille Accueil.',
        [('Niche',27),('Mot cherché sur Google',24),('Recherches par mois',12),('Prix du clic (€)',10),('Prix de vente visé (€)',12),('Coût livré estimé (€)',12),
         ('Coût livré maximum (€)',12),('Reste par vente après pub (€)',14),('Passe tes critères ?',30),('Risque principal',42),('Confiance',12),('Statut',22),('D\'où viennent les chiffres',52),('Date',12)],
        rows, {3:'#,##0',4:'0.00',5:'0.00',6:'0.00',7:'0.00',8:'0.00'})
    couleur(ws, f'I5:I{f}', 'I5', [('Oui', VERT), ('Non', ROUGE), ('À vérifier', ORANGE)])

    # Produits
    ordre = {'À classer':0,'À suivre':1,'Vu':2}; cle = lambda r: ordre.get(r['statut'], 3)
    P.sort(key=lambda r: (cle(r), -(n(r['pubs_actives']) or 0)))
    et = {'scaling':'monte','emerging':'débute','peak':'au plus haut','saturated':'saturé','declining':'baisse'}
    rows = [[r['produit'], r['boutique'], r['statut'], n(r['prix_usd']), f'=IF(D{i}="","",ROUND(D{i}/Accueil!$C$12,2))', n(r['prix_median_usd']), n(r['vendeurs']),
             n(r['pubs_actives']), n(r['pubs_30j']), et.get(r['etape'], r['etape'] or None), r['remarque'], r['premiere_vue'], r['derniere_vue']] for i, r in enumerate(P, 5)]
    ws, f = feuille(wb, 'Produits', 'Produits repérés', 'Beaucoup de publicités ne prouvent pas que le produit rapporte. Clique sur le nom pour ouvrir la fiche Brandsearch.',
        [('Produit',44),('Boutique',25),('Statut',13),('Prix ($)',10),('Prix (€)',10),('Prix du milieu du marché ($)',13),('Vendeurs',10),('Pubs Facebook actives',12),
         ('Pubs lancées en 30 jours',12),('Marché',13),('Remarque',50),('Vu la 1re fois',12),('Dernière mesure',12)], rows, {4:'#,##0.00',5:'#,##0.00',6:'#,##0.00',7:'0',8:'#,##0',9:'#,##0'}, [r['lien'] for r in P])
    couleur(ws, f'C5:C{f}', 'C5', STATUTS)

    # Boutiques
    ordre = {'À classer':0,'À suivre':1,'Concurrent':2,'Vu':3}
    B.sort(key=lambda r: (ordre.get(r['statut'], 4), -(n(r['visites']) or 0)))
    rows = [[r['boutique'], r['famille'], r['statut'], n(r['visites']), n(r['visites_1re']), f'=IF(OR(E{i}="",E{i}=0),"",D{i}/E{i}-1)',
             None if r['croissance_90j'] in ('', '100', '100.0') else n(r['croissance_90j'])/100, None if r['google_payant'] == '' else n(r['google_payant'])/100,
             n(r['annonces_google']), n(r['pubs_meta']), n(r['prix_moyen']), r['devise'] or None, n(r['produits']), r['creee'] or None, r['remarque'], r['premiere_vue'], r['derniere_vue']] for i, r in enumerate(B, 5)]
    ws, f = feuille(wb, 'Boutiques', 'Boutiques repérées', 'Visites estimées par Brandsearch. Case vide = inconnu. Hausse sur 90 jours vide = boutique trop récente ou donnée absente.',
        [('Boutique',28),('Ce qu\'elle vend',30),('Statut',13),('Visites par mois',11),('Visites, 1re mesure',11),('Évolution depuis la 1re mesure',13),('Hausse sur 90 jours',11),('Part Google payant',11),
         ('Annonces Google',11),('Pubs Facebook',11),('Prix moyen',10),('Devise',8),('Nombre de produits',11),('Créée vers',11),('Remarque',50),('Vue la 1re fois',12),('Dernière mesure',12)],
        rows, {4:'#,##0',5:'#,##0',6:'0%',7:'#,##0%',8:'0%',9:'#,##0',10:'#,##0',11:'#,##0.00',13:'#,##0'}, [r['lien'] for r in B])
    couleur(ws, f'C5:C{f}', 'C5', STATUTS)

    # Mots-clés
    hors = re.compile(r"couverture chauffante|gants chauffants|veste chauff|chaussettes chauff|sacoche bandou|bonnet satin|massage|masseur|acupression|coccyx|épil|lisseur|brosse soufflante|sèche cheveux|barbe|ongles|hydropulseur|pressoth|infrarouge|luminoth|gilet lesté|bijoux", re.I)
    rows = [[k, v, c, d, f'=IF(C{i}="","",IF(D{i}="USD",C{i}/Accueil!$C$12,C{i}))', f'=IF(B{i}>=Accueil!$C$7,"Oui","Non")',
             f'=IF(E{i}="","",ROUND((Accueil!$C$10+E{i}/Accueil!$C$8)/(Accueil!$C$9-Accueil!$C$11*Accueil!$C$13),0))',
             'Écarté : mode, beauté ou santé' if hors.search(k) else None, dt] for i, (k, v, c, d, dt) in enumerate(K, 5)]
    ws, f = feuille(wb, 'Recherches Google', 'Ce que les Français cherchent sur Google', 'Source : Semrush France, relevés de décembre 2026. Un mot très cherché peut rester un mauvais produit : marques connues, prix cassés, colis lourd.',
        [('Mot cherché',36),('Recherches par mois',13),('Prix du clic relevé',11),('Devise',9),('Prix du clic (€)',11),('Assez de demande ?',12),('Prix de vente minimum conseillé (€)',16),('Règle',32),('Relevé le',12)],
        rows, {2:'#,##0',3:'0.00',5:'0.00',7:'#,##0'})
    couleur(ws, f'F5:F{f}', 'F5', [('Oui', VERT)])

    # Concurrents
    rows = []
    for r in releves:
        for b, d in sorted((r.get('boutiques') or {}).items(), key=lambda z: -z[1]['visites']):
            rows.append([b, r['date'], d['visites'], d.get('croissance_30j', 0)/100, None if d.get('croissance_90j') in (None, 100) else d['croissance_90j']/100, d.get('annonces_google'), d.get('pubs_meta'), d.get('maj')])
    rows.sort(key=lambda r: r[1], reverse=True)
    feuille(wb, 'Concurrents horloges', 'Concurrents horloges, jour par jour', 'Même date de mise à jour = Brandsearch n\'a pas rafraîchi la donnée : cela ne prouve pas que la boutique est stable.',
        [('Boutique',28),('Date du relevé',13),('Visites par mois',12),('Hausse sur 30 jours',12),('Hausse sur 90 jours',12),('Annonces Google',11),('Pubs Facebook',11),('Donnée mise à jour le',14)], rows, {3:'#,##0',4:'0%',5:'0%'})
    rows = []
    for r in reversed(releves):
        for b, l in (r.get('meilleures_ventes') or {}).items():
            if isinstance(l, list): rows += [[b, r['date'], x['rang'], x['titre'], x['prix']] for x in l if isinstance(x, dict) and 'rang' in x]
    feuille(wb, 'Meilleures ventes horloges', 'Meilleures ventes des concurrents, jour par jour', 'Classement affiché par la boutique : il donne un ordre, pas un nombre de ventes.',
        [('Boutique',26),('Date du relevé',13),('Rang',8),('Horloge',48),('Prix (€)',11)], rows, {5:'0.00'})

    # Accueil
    a.column_dimensions['A'].width = 2; a.column_dimensions['B'].width = 46; a.column_dimensions['C'].width = 16; a.column_dimensions['D'].width = 78
    a['B1'] = 'Veille produits et niches'; a['B1'].font = F(size=18, bold=True, color=BRUN)
    a['B2'] = f'Dernière mise à jour : {"/".join(reversed(derniere.split("-")))}'; a['B2'].font = F(color='6A4531')
    a['B3'] = 'Vente en France par Google Ads. Mode, bijoux, nourriture, compléments, beauté et santé sont exclus.'; a['B3'].font = F(color='6A4531')
    def bande(l, *t):
        for j, x in enumerate(t, 2):
            c = a.cell(l, j, x); c.font = F(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor=BRUN)
    bande(6, 'Réglages (tu peux changer les cases jaunes)', 'Valeur', 'À quoi ça sert')
    for l, (t, v, e, fm) in enumerate([
        ('Recherches minimum par mois', 10000, 'Ton critère de forte demande.', '#,##0'),
        ('Ventes pour 100 clics', 0.01, 'Hypothèse prudente : 1 vente pour 100 clics. Inconnue tant que tu n\'as pas testé.', '0.0%'),
        ('Part du prix qui te reste avant produit et pub', 0.657, 'Règle D-34 du projet : après taxes, frais de paiement et retours.', '0.0%'),
        ('Frais fixes par commande (€)', 0.25, 'Règle D-34 du projet.', '0.00'),
        ('Marge de sécurité', 1.2, 'Le coût livré maximum est divisé par ce nombre, soit 20 % de sécurité.', '0.00'),
        ('Dollars pour 1 €', 1.08, 'Taux utilisé par Brandsearch dans ses fiches.', '0.00'),
        ('Coût livré visé, en part du prix', 0.25, 'Sert au prix de vente minimum conseillé dans « Recherches Google ».', '0%')], 7):
        a.cell(l, 2, t).font = F(); c = a.cell(l, 3, v); c.font = F(color='0000FF'); c.fill = PatternFill('solid', fgColor=JAUNE); c.number_format = fm
        a.cell(l, 4, e).font = F(color='6A4531')
    bande(16, 'Contenu', 'Lignes', 'Ce que tu y trouves')
    for l, (t, col, e) in enumerate([('Top produits','A','Les produits classés du meilleur au moins bon, avec une note sur 10.'),('Top boutiques','A','Les 20 meilleures boutiques, avec une note sur 10.'),('Grandes niches','A','Les grandes niches à garder ou à écarter.'),('Choix de niches','A','Les sous-niches de chaque grande niche.'),('Niches','A','Les niches étudiées, avec le calcul de marge et le verdict.'),('Produits','A','Les produits repérés, leur prix et leurs publicités.'),
        ('Boutiques','A','Les boutiques vues, ce qu\'elles vendent et leur trafic.'),('Recherches Google','A','Les mots cherchés en France et le prix du clic.'),
        ('Concurrents horloges','A','Le suivi quotidien de tes concurrents.'),('Meilleures ventes horloges','A','Leurs 10 meilleures ventes, jour par jour.')], 17):
        c = a.cell(l, 2, t); c.hyperlink = f"#'{t}'!A1"; c.font = F(color='0563C1', underline='single')
        c = a.cell(l, 3, f"=COUNTA('{t}'!{col}5:{col}5000)"); c.font = F(); c.number_format = '#,##0'; a.cell(l, 4, e).font = F()
    bande(29, 'Statuts', '', '')
    for l, (t, e, fd) in enumerate([('À suivre','Intéressant pour Google, à creuser.',VERT),('Concurrent','Vend des horloges murales.','DDEBF7'),('Vu','Noté pour mémoire, pas de suite prévue.',None),
        ('Écartée ou Écarté','Ne convient pas : la raison est dans « Remarque ».',GRIS),('À classer','Ajouté automatiquement, pas encore étudié.',ORANGE)], 30):
        c = a.cell(l, 2, t); c.font = F(); a.cell(l, 4, e).font = F()
        if fd: c.fill = PatternFill('solid', fgColor=fd)
    a['B37'] = 'Ce fichier est reconstruit à chaque veille : garde tes notes ailleurs, ou envoie-les à Claude pour qu\'elles y soient ajoutées.'; a['B37'].font = F(italic=True, color='6A4531')
    a.page_setup.orientation = 'landscape'; a.page_setup.fitToHeight = 1; a.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(f'{R}/VEILLE-PRODUITS.xlsx')
    print({w.title: w.max_row - 4 for w in wb.worksheets[1:]}, '| à classer :', sum(r['statut'] == 'À classer' for r in B + P))

if __name__ == '__main__':
    fusion(); classeur()
    for t, l in CLASSEMENT:
        print(t); [print(*x, sep=' | ') for x in l[:10]]
