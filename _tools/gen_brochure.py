#!/usr/bin/env python3
"""
BROCHURE DU CHALET 6511 — LES DEUX ALPES.

Reprend le gabarit et la CSS de la brochure des Airelles : la page A4, le
feuilletage, les classes de mise en page. Seul le contenu change.

CE QUI STRUCTURE CETTE BROCHURE, ET QUI EST PROPRE A CE BIEN.

Le chalet se vend ENTIER ou EN DEUX LOTS INDEPENDANTS. Ce n'est pas un detail
de page interieure : c'est l'argument du mandat. Un acquereur qui recule devant
3,9 M€ ne repart pas, on lui propose Gilda a 1,5 M€ dans le meme chalet. Les
trois prix sont donc annonces des la page trois, et chaque lot a ses pages.

LES INTERDITS DU BRIEF DE PRODUCTION, RESPECTES ICI SANS EXCEPTION.

  - Aucune recuperation de TVA, aucun avantage fiscal. On n'est pas dans le
    neuf. L'argument est l'inverse : pleine propriete, liberte d'usage.
  - Jamais la liaison Alpe d'Huez (abandonnee le 27 juillet 2023).
  - Jamais les JO 2030 : la station n'est pas site d'epreuve.
  - Jamais « salle de cinema » : c'est une salle de sport avec un espace de
    projection.
  - Jamais « 200 m des pistes ». La seule valeur est 300 m de la telecabine
    du Diable. L'annonce en ligne se trompe.
  - Jamais la marge de negociation ni l'anciennete de la mise en vente.
  - Aucune promesse de finitions parfaites : elle se retourne a la premiere
    visite. On vend le volume, le terrain plat, et la vue.
  - « De fin novembre a debut juillet », jamais « huit mois » ni « toute
    l'annee ».

PHOTOS ECARTEES, sur consigne du brief : l'espace de projection (decor date)
et le niveau -2 (mur rouge). La cuisine de Gilda est recadree pour sortir le
sol rouge du champ.

Le nom du medecin batisseur n'apparait pas : l'accord d'Edouard n'est pas
encore donne (point ouvert du brief).

Usage : python3 _tools/gen_brochure.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# A CONFIRMER : numero de contact pour ce mandat. Celui-ci est celui des
# Airelles ; il doit etre remplace par le bon avant diffusion.
CONTACT_URL = ""
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.4 1.3 4.9L2 22l5.3-1.4c1.4.8 3 1.2 4.7 1.2 5.5 0 10-4.5 10-10S17.5 2 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3.2.8.9-3.1-.2-.3c-.8-1.3-1.3-2.8-1.3-4.4C3.6 7.4 7.4 3.6 12 3.6s8.4 3.8 8.4 8.4-3.8 8.2-8.4 8.2z"/><path d="M17.5 14.4c-.3-.2-1.7-.9-2-1-.3-.1-.4-.2-.6.1-.2.3-.7.9-.9 1.1-.2.2-.3.2-.6.1-.3-.2-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.5-.5c.1-.2.2-.3.3-.5 0-.2 0-.4-.1-.5l-.9-2.1c-.2-.5-.4-.5-.6-.5h-.5c-.2 0-.5.1-.7.3-.3.3-1 .9-1 2.3s1 2.7 1.2 2.9c.1.2 2 3.1 5 4.3.7.3 1.2.5 1.6.6.7.2 1.3.2 1.8.1.6-.1 1.7-.7 1.9-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3z"/></svg>'

CSS = r"""
:root{--nuit:#0B1019;--bois:#0E141C;--miel:#8C5F24;--cta:#8A5E25;--ambre:#E2A85C;--neige:#FBFAF7;--neige2:#EFEAE3;--glacier:#1E3A5C;--glacier2:#3E6A93;--givre:#EAF0F6;--givre2:#F3F6FA;--encre:#1B1612;--gris:rgba(27,22,18,.62);--ligne:rgba(27,22,18,.14);--serif:'Cormorant Garamond','Times New Roman',serif;--sans:'Jost',-apple-system,sans-serif;--scale:1}
*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{background:#15171B}
body{font-family:var(--sans);color:var(--encre);font-size:10.5pt;line-height:1.55;font-weight:300;padding:1.25rem 1rem 6rem;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
em{font-style:italic;color:var(--miel)}
.brochure{max-width:210mm;margin:0 auto;position:relative}
.page{width:210mm;height:297mm;margin:0 auto calc(1.5rem - (1 - var(--scale))*297mm);background:var(--neige);position:relative;overflow:hidden;box-shadow:0 16px 48px rgba(0,0,0,.45);padding:20mm 18mm;display:none;animation:fadeIn 320ms ease-out;transform:scale(var(--scale));transform-origin:top center}
.page.is-active{display:block}
.page--dark{background:var(--nuit);color:var(--neige);--miel:var(--ambre)}
.page--wood{background:var(--bois);color:var(--neige);--miel:var(--ambre)}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
.eyebrow{font-size:7.5pt;letter-spacing:.32em;text-transform:uppercase;color:var(--miel);margin-bottom:3mm;font-weight:400}
.h2{font-family:var(--serif);font-weight:400;font-size:27pt;line-height:1.05;margin-bottom:5mm}
.rule{width:16mm;height:1px;background:var(--miel);margin:0 0 6mm}
.body{color:var(--gris);margin-bottom:4mm}
.page--dark .body,.page--wood .body{color:rgba(246,242,234,.75)}
.photo{position:relative;overflow:hidden;border-radius:1px}
.photo img{width:100%;height:100%;object-fit:cover}
.persp::after{content:attr(data-p);position:absolute;right:2.5mm;bottom:2mm;font-size:6pt;color:rgba(255,255,255,.85);text-shadow:0 1px 2px rgba(0,0,0,.6);letter-spacing:.04em}
.cap{font-size:8pt;color:var(--gris);margin-top:2mm}
.page-num{position:absolute;bottom:10mm;right:18mm;font-size:7.5pt;letter-spacing:.3em;color:var(--gris)}
.page--dark .page-num,.page--wood .page-num{color:rgba(246,242,234,.5)}
.page-num::before{content:'';display:inline-block;width:6mm;height:1px;background:var(--miel);vertical-align:middle;margin-right:2.5mm}
.brand-foot{position:absolute;bottom:10mm;left:18mm;font-family:var(--serif);font-size:9pt;letter-spacing:.2em;color:var(--gris)}
.page--dark .brand-foot,.page--wood .brand-foot{color:rgba(246,242,234,.5)}
.page-contact{position:absolute;bottom:8.5mm;left:50%;transform:translateX(-50%);display:inline-flex;align-items:center;gap:2mm;padding:2.2mm 5mm;background:#25D366;color:#fff;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;font-weight:500;text-decoration:none;border-radius:100px;white-space:nowrap;box-shadow:0 4px 12px rgba(37,211,102,.3);z-index:3}
.page-contact:hover{background:#128C7E}
.page-contact svg{width:3.6mm;height:3.6mm;fill:currentColor}
/* Couverture */
.cover{padding:0;color:#fff;background:var(--nuit);--miel:var(--ambre)}
.cover>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.cover::before{content:'';position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.92) 0%,rgba(0,0,0,.46) 26%,rgba(0,0,0,0) 54%,rgba(0,0,0,0) 80%,rgba(0,0,0,.30) 100%);z-index:1}
.cover::after{content:'';position:absolute;inset:7mm;border:1px solid rgba(226,168,92,.45);z-index:2;pointer-events:none}
.cover__c{position:relative;z-index:3;height:100%;display:flex;flex-direction:column;justify-content:space-between;padding:20mm 18mm 18mm}
.cover__brand img{width:42mm;height:auto;display:block}
.cover__brand small{display:block;font-size:6.8pt;letter-spacing:.3em;text-transform:uppercase;color:rgba(255,255,255,.75);margin-top:2mm}
.cover__pill{display:inline-flex;align-items:center;gap:2.2mm;padding:2mm 4.5mm;border:1px solid rgba(226,168,92,.6);border-radius:100px;font-size:7.2pt;letter-spacing:.22em;text-transform:uppercase;margin-bottom:6mm}
.cover__pill i{width:1.6mm;height:1.6mm;background:var(--ambre);transform:rotate(45deg)}
.cover h1{font-family:var(--serif);font-weight:400;font-size:56pt;line-height:.95;letter-spacing:.02em;text-transform:uppercase}
.cover h1 em{display:block;text-transform:none;font-weight:300;color:var(--ambre);font-size:.72em;letter-spacing:0;margin-top:2mm}
.cover__sub{font-size:10.5pt;max-width:120mm;margin-top:6mm;color:rgba(255,255,255,.88)}
.cover__meta{display:flex;justify-content:space-between;align-items:center;gap:6mm;margin-top:9mm;padding-top:4mm;border-top:1px solid rgba(255,255,255,.22);font-size:6.8pt;letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.65)}
.cover__wa{display:inline-flex;align-items:center;gap:1.8mm;color:#fff;text-decoration:none;letter-spacing:.14em}
.cover__wa svg{width:3.6mm;height:3.6mm;fill:#25D366}
.cover .persp-c{position:absolute;right:18mm;top:20mm;z-index:3;font-size:6pt;opacity:.7}
/* Manifeste */
.manif{padding:0}
.manif__img{position:relative;height:168mm;overflow:hidden}
.manif__img img{width:100%;height:100%;object-fit:cover}
.manif__img::after{content:'';position:absolute;inset:auto 0 0 0;height:40%;background:linear-gradient(to top,var(--nuit),transparent)}
.manif__c{padding:2mm 18mm 0}
.manif .h2{font-size:30pt}
.mstats{display:grid;grid-template-columns:repeat(3,1fr);margin-top:7mm;border-top:1px solid rgba(226,168,92,.35)}
.mstats div{padding:5mm 0 0}
.mstats strong{display:block;font-family:var(--serif);font-weight:300;font-size:26pt;line-height:1;color:var(--ambre);font-variant-numeric:lining-nums}
.mstats span{display:block;margin-top:1.5mm;font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:rgba(246,242,234,.65)}
/* Avant/après */
.ba2{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:6mm 0}
.ba2 .photo{aspect-ratio:4/3}
.tag{position:absolute;left:2.5mm;top:2.5mm;background:rgba(8,12,19,.7);color:#fff;font-size:6.5pt;letter-spacing:.2em;text-transform:uppercase;padding:1mm 2.5mm}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:8mm}
/* Stats */
.stats{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ligne);border-left:1px solid var(--ligne);margin:6mm 0 8mm}
.stats div{border-right:1px solid var(--ligne);border-bottom:1px solid var(--ligne);padding:6mm 4mm}
.stats strong{display:block;font-family:var(--serif);font-weight:300;font-size:24pt;line-height:1;color:var(--miel);font-variant-numeric:lining-nums}
.stats span{display:block;margin-top:2mm;font-size:7.5pt;letter-spacing:.14em;text-transform:uppercase;color:var(--gris)}
.page--dark .stats,.page--dark .stats div{border-color:rgba(246,242,234,.16)}
.page--dark .stats span{color:rgba(246,242,234,.65)}
.page--dark .stats strong{color:var(--ambre)}
.checks{list-style:none;columns:2;column-gap:8mm}
.checks li{position:relative;padding-left:6mm;margin-bottom:2.5mm;break-inside:avoid}
.checks li::before{content:'';position:absolute;left:0;top:.7em;width:3.5mm;height:1px;background:var(--miel)}
.h3{font-family:var(--serif);font-size:15pt;font-weight:500;margin-bottom:3mm}
/* Matières */
.mat{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-top:5mm}
.mat div{border-top:1px solid var(--miel);padding-top:3mm}
.mat strong{display:block;font-family:var(--serif);font-size:13pt;font-weight:500}
.mat span{font-size:8pt;color:var(--gris)}
/* Tableau */
table{width:100%;border-collapse:collapse;margin:6mm 0 4mm;font-size:9pt}
th{font-size:6.8pt;letter-spacing:.18em;text-transform:uppercase;color:var(--gris);font-weight:400;text-align:left;padding:2.5mm 2mm;border-bottom:1px solid var(--encre)}
td{padding:3.2mm 2mm;border-bottom:1px solid var(--ligne)}
td.n{font-family:var(--serif);font-size:13pt}
td.p,td.n,.lot-head .price strong,.sim strong,.specs strong{font-variant-numeric:lining-nums tabular-nums}
td.p{font-family:var(--serif);font-size:12.5pt;text-align:right;white-space:nowrap}
th:last-child{text-align:right}
tr.star td{background:rgba(148,101,38,.08)}
.status{display:inline-flex;gap:2mm;align-items:center;font-size:8.5pt;margin-top:2mm}
.status i{width:2.2mm;height:2.2mm;border-radius:50%;background:var(--miel)}
.note{font-size:7.5pt;color:var(--gris);margin-top:3mm}
/* Page lot */
.lot-head{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid var(--ligne);padding-bottom:4mm;margin-bottom:5mm}
.lot-head .h2{margin:0}
.lot-head .price{text-align:right}
.lot-head .price strong{display:block;font-family:var(--serif);font-weight:400;font-size:24pt;line-height:1}
.lot-head .price span{font-size:7pt;letter-spacing:.2em;text-transform:uppercase;color:var(--gris)}
.plan{background:#fff;border:1px solid var(--ligne);padding:3mm;height:150mm;display:flex;align-items:center;justify-content:center}
.plan img{max-height:100%;width:auto;max-width:100%;object-fit:contain}
.specs{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:5mm}
.specs small{display:block;font-size:6.8pt;letter-spacing:.18em;text-transform:uppercase;color:var(--gris)}
.specs strong{font-family:var(--serif);font-weight:500;font-size:12.5pt;line-height:1.2}
.lotbox{display:grid;grid-template-columns:1fr 1.4fr;gap:5mm;margin-top:6mm;border-top:1px solid var(--ligne);padding-top:5mm}
.lotbox .big{font-size:26pt}
.lotbox ul{list-style:none;columns:2;column-gap:5mm;font-size:8.5pt}
.lotbox li{padding:1mm 0 1mm 4.5mm;position:relative;break-inside:avoid}
.lotbox li::before{content:'';position:absolute;left:0;top:.75em;width:2.5mm;height:1px;background:var(--miel)}
.extra{margin-top:4mm;display:inline-block;background:rgba(148,101,38,.14);padding:1.5mm 3mm;font-size:8.5pt}
/* TVA */
.sim{border:1px solid var(--ligne);margin:5mm 0}
.sim div{display:flex;justify-content:space-between;padding:3.2mm 5mm;border-bottom:1px solid var(--ligne)}
.sim div:last-child{border-bottom:0}
.sim strong{font-family:var(--serif);font-weight:500;font-size:12.5pt}
.sim .tot{background-color:var(--nuit);color:var(--neige)}
.sim .tot strong{color:var(--ambre);font-size:14pt}
.sim .rec strong{color:#5E7D5A}
.big{font-family:var(--serif);font-weight:300;font-size:46pt;line-height:1;color:var(--miel);font-variant-numeric:lining-nums}
.page--dark .big,.page--wood .big{color:var(--ambre)}
.bigl{font-size:9pt;color:var(--gris);margin-top:2mm}
.page--dark .bigl,.page--wood .bigl{color:rgba(246,242,234,.7)}
.yield{display:inline-block;margin-top:4mm;border:1px solid var(--ambre);color:var(--ambre);padding:2mm 4mm;font-size:8.5pt;letter-spacing:.06em}
.pts{display:grid;grid-template-columns:1fr 1fr;gap:6mm 8mm;margin-top:8mm}
.pts strong{display:block;font-family:var(--serif);font-weight:500;font-size:14pt;margin-bottom:1.5mm}
.pts p{font-size:9pt;color:var(--gris)}
.page--dark .pts p,.page--wood .pts p{color:rgba(246,242,234,.72)}
.num{display:block;font-family:var(--serif);color:var(--miel);margin-bottom:1mm}
/* Station */
.seasons2{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:5mm}
.seasons2 .photo{height:62mm}
.seasons2 ul{list-style:none;margin-top:3mm;font-size:9pt}
.seasons2 li{padding:1.3mm 0;border-bottom:1px solid var(--ligne)}
/* Calendrier */
.tl{border-left:1px solid var(--miel);margin:8mm 0 8mm 2mm;padding-left:8mm}
.tl div{position:relative;margin-bottom:8mm}
.tl div::before{content:'';position:absolute;left:-10mm;top:2.2mm;width:3.5mm;height:3.5mm;border-radius:50%;background:var(--miel)}
.tl strong{display:block;font-family:var(--serif);font-size:17pt;font-weight:400}
.tl span{color:rgba(246,242,234,.75)}
/* Fin */
.final{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;height:100%;position:relative;z-index:2}
.final .h2{font-size:34pt}
.final .body{max-width:120mm}
.final__btn{display:inline-flex;margin-top:8mm;padding:4mm 8mm;background:var(--cta);color:#fff;text-decoration:none;font-size:8pt;letter-spacing:.22em;text-transform:uppercase}
.final__legal{position:absolute;left:18mm;right:18mm;bottom:12mm;text-align:center;font-size:6.5pt;color:rgba(246,242,234,.5);z-index:2}
.back{display:inline-block;margin-top:6mm;font-size:7.5pt;letter-spacing:.2em;text-transform:uppercase;color:rgba(246,242,234,.7)}
/* Habillage alpin des pages claires : bleu glacier, crêtes, pictos */
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif){background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 120' preserveAspectRatio='none'%3E%3Cpath d='M0 120V74l58-26 34 14 56-38 30 26 24-14 52 40 40-30 44 22 50-48 46 44 34-16 50 30 32-14 50 22v68z' fill='%23DFE8F1'/%3E%3Cpath d='M407 20l-18 17 9-2 9 6 7-8 10 3z' fill='%23FFFFFF'/%3E%3Cpath d='M0 120V96l66-18 52 14 62-24 58 26 64-20 56 18 60-22 80 20 50-10 52 8v52z' fill='%23CFDCE8'/%3E%3C/svg%3E") no-repeat center bottom/100% 38mm,linear-gradient(180deg,#FCFBF8 0%,#FBFAF7 55%,#EEF3F8 100%)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif)::before{content:'';position:absolute;left:0;right:0;top:0;height:2.2mm;background:linear-gradient(90deg,var(--glacier) 0%,var(--glacier2) 70%,var(--ambre) 100%)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif)::after{content:'';position:absolute;top:9mm;right:18mm;width:9mm;height:9mm;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M1 21L9 7l4.5 7.5L16 10l7 11z' fill='%233E6A93'/%3E%3Cpath d='M9 7l2.4 4.1-1.5-.8-1.3 1-1.3-.9z' fill='%23FFFFFF'/%3E%3C/svg%3E") no-repeat center/contain;opacity:.55}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .eyebrow{display:flex;align-items:center;gap:2.2mm;color:var(--glacier2)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .eyebrow::before{content:'';width:4.2mm;height:4.2mm;flex:none;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M1 21L9 7l4.5 7.5L16 10l7 11z' fill='%233E6A93'/%3E%3Cpath d='M9 7l2.4 4.1-1.5-.8-1.3 1-1.3-.9z' fill='%23FFFFFF'/%3E%3C/svg%3E") no-repeat center/contain}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .h2 em{color:var(--miel)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .rule{width:26mm;height:2px;background:linear-gradient(90deg,var(--miel) 0 55%,var(--glacier2) 55% 100%)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .stats{border:0;gap:3mm;margin:6mm 0 7mm}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .stats div{border:0;border-top:2px solid var(--miel);background:linear-gradient(160deg,#FFFFFF 0%,var(--givre) 100%);box-shadow:0 2px 10px rgba(30,58,92,.07);position:relative}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .stats div::after{content:'';position:absolute;top:4mm;right:3.5mm;width:4.5mm;height:4.5mm;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M1 21L9 7l4.5 7.5L16 10l7 11z' fill='%233E6A93'/%3E%3Cpath d='M9 7l2.4 4.1-1.5-.8-1.3 1-1.3-.9z' fill='%23FFFFFF'/%3E%3C/svg%3E") no-repeat center/contain;opacity:.4}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .stats strong{color:var(--glacier)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .checks li,.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .lotbox li{padding-left:7mm}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .checks li::before,.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .lotbox li::before{width:4.2mm;height:4.2mm;top:.22em;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Ccircle cx='10' cy='10' r='10' fill='%231E3A5C'/%3E%3Cpath d='M6 10.4l2.7 2.6L14 7.6' stroke='%23E2A85C' stroke-width='1.9' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") no-repeat center/contain}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .h3{color:var(--glacier);display:flex;align-items:center;gap:2.5mm}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .h3::before{content:'';width:2.2mm;height:2.2mm;background:var(--ambre);transform:rotate(45deg);flex:none}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .photo{box-shadow:0 8px 24px rgba(30,58,92,.16);border-radius:2px}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .mat div{border-top:2px solid var(--glacier2);background:rgba(255,255,255,.7);padding:3mm}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .specs>div{background:var(--givre2);border-left:2px solid var(--miel);padding:2.5mm 3mm}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) th{color:var(--glacier2);border-bottom-color:var(--glacier)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) tr.star td{background:rgba(62,106,147,.09)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .sim{border-color:rgba(30,58,92,.18);background:rgba(255,255,255,.75)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .sim .tot{background-color:var(--glacier);background-image:linear-gradient(90deg,var(--glacier) 0%,#16263A 100%)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .seasons2 li{border-bottom-color:rgba(30,58,92,.14)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .lot-head{border-bottom:2px solid transparent;border-image:linear-gradient(90deg,var(--glacier2),var(--ambre)) 1}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .plan{border-color:rgba(30,58,92,.16);box-shadow:0 6px 20px rgba(30,58,92,.08)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .extra{background:var(--givre);color:var(--glacier)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .num{color:var(--glacier2)}
.page:not(.page--dark):not(.page--wood):not(.cover):not(.manif) .page-num::before{background:var(--glacier2)}
/* Navigation */
.nav-bar{position:fixed;bottom:1.25rem;left:50%;transform:translateX(-50%);background:rgba(8,12,19,.94);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);padding:.45rem .6rem;border-radius:100px;display:flex;align-items:center;gap:.35rem;z-index:1000;box-shadow:0 14px 40px rgba(0,0,0,.4)}
.nav-btn{width:44px;height:44px;display:flex;align-items:center;justify-content:center;background:transparent;border:0;color:#F6F2EA;cursor:pointer;border-radius:50%}
.nav-btn:hover{background:rgba(246,242,234,.1)}
.nav-btn:disabled{opacity:.25;cursor:default}
:focus-visible{outline:2px solid var(--ambre);outline-offset:3px}
.nav-btn svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:1.8}
.nav-counter{font-size:.7rem;letter-spacing:.2em;color:var(--ambre);font-family:var(--serif);padding:0 .7rem;min-width:64px;text-align:center;white-space:nowrap}
.nav-dots{display:flex;gap:5px;padding:0 .5rem 0 .75rem;border-left:1px solid rgba(246,242,234,.15);margin-left:.25rem}
.dot{width:6px;height:6px;border-radius:50%;background:rgba(246,242,234,.25);border:0;cursor:pointer;padding:0}
.dot.is-active{background:var(--ambre);transform:scale(1.45)}
.lang{position:fixed;top:1rem;right:1rem;z-index:1000;display:flex;gap:.3rem;background:rgba(8,12,19,.85);padding:.35rem .5rem;border-radius:100px;font-size:.7rem;letter-spacing:.16em}
.lang a{color:#F6F2EA;text-decoration:none;padding:.2rem .45rem;opacity:.55}
.lang a.is-active{opacity:1;color:var(--ambre)}
/* Pages A4 : la dernière photo remplit l'espace libre jusqu'au pied de page */
@media (min-width:907px){
  .page.is-active:not(.cover){display:flex;flex-direction:column;padding-bottom:24mm}
  .page>*{flex-shrink:0}
  .page>.photo.grow,.page>.cols.grow{flex:1 1 0;min-height:30mm;height:auto!important}
  .page>.cols.grow>.photo{height:100%!important}
  .manif.is-active .manif__img{flex:1 1 0;height:auto;min-height:150mm}
  .manif.is-active{padding-bottom:26mm}
}
/* Responsive : sous la largeur A4, les pages s'empilent */
@media (max-width:906px){
  body{padding:0 0 6rem;font-size:10pt}
  .page{width:100%;height:auto;min-height:0;padding:12mm 7mm 26mm;margin:0 0 .75rem;transform:none}
  .cover{min-height:92vh;padding:0}
  .cover__c{min-height:92vh;padding:16mm 7mm 10mm}
  .cover .persp-c{top:auto;bottom:4mm;right:7mm}
  .cover::after{inset:4mm}
  .manif__img{height:62vw}
  .manif__c{padding:2mm 7mm 0}
  .cover__meta{flex-direction:column;align-items:flex-start}
  .cover h1{font-size:40pt}
  .h2{font-size:22pt}
  .cols,.ba2,.seasons2,.pts{grid-template-columns:1fr}
  .stats{grid-template-columns:repeat(2,1fr)}
  .mat,.specs{grid-template-columns:repeat(2,1fr)}
  .checks{columns:1}
  .plan{height:auto}
  .photo[style*="height"]{height:56vw!important}
  table{font-size:8pt}
  th:nth-child(5),td:nth-child(5){display:none}
  .final{min-height:80vh}
  .final__legal{position:static;margin-top:8mm}
  .page-contact{bottom:8mm;white-space:normal;text-align:center;line-height:1.4;width:max-content;max-width:calc(100% - 14mm);justify-content:center}
  .brand-foot,.page-num{display:none}
  .nav-dots{display:none}
}
/* Mobile : chaque page tient entière dans l'écran, sans défilement */
@media (max-width:906px){
  body{padding:0;overflow:hidden}
  .brochure{height:var(--avail,100svh);overflow:hidden}
  .page.is-active{display:flex;flex-direction:column;width:var(--mw,100vw);height:var(--mh,100svh);min-height:0;margin:0;padding:10mm 6mm 15mm;transform:scale(var(--mz,1));transform-origin:top left}
  .page.is-active>*{flex-shrink:0}
  .cover.is-active,.manif.is-active{padding:0}
  .cover,.cover__c{min-height:0}
  .cover__c{height:100%;padding:14mm 7mm 9mm}
  .page>.photo,.page>.plan,.manif__img{flex:1 1 0!important;min-height:60px;height:auto!important}
  .page>.cols:has(>.photo){grid-template-columns:1fr 1fr;flex:1 1 0!important;min-height:60px}
  .page>.cols>.photo{height:100%!important;min-height:0}
  .ba2,.seasons2{grid-template-columns:1fr 1fr}
  .ba2 .photo,.seasons2 .photo{height:28vw!important}
  .final{min-height:0;height:auto;flex:1 1 auto}
  .page-contact{bottom:4mm}
  .page.is-active:not(.cover):not(.manif){padding-top:12mm}
  .page:not(.cover):not(.manif)::after{display:none}
  .stats{grid-template-columns:repeat(3,1fr)!important;gap:2mm!important}
  .stats div{padding:3.5mm 2.5mm!important}
  .stats strong{font-size:18pt}
  .stats span{font-size:6.5pt;letter-spacing:.08em}
  .stats div::after{display:none}
  .lang{top:auto;bottom:calc(1.25rem + 14px);right:.4rem;padding:.3rem .35rem;font-size:.62rem}
  .nav-bar{left:calc(50% - 30px)}
}
/* IMPRESSION ET PDF.
   Sans la regle @page, Chrome ne connait pas le format cible et rend tout
   sur une seule page : la brochure des Airelles sort en 8 pages au lieu de
   20 pour cette raison. On declare donc le A4 exact, marges nulles, et on
   force une coupure apres chaque page sauf la derniere — un page-break-after
   sur la derniere ajoute une page blanche a la fin. */
@page{size:210mm 297mm;margin:0}
@media print{
  html,body{background:#fff;padding:0;margin:0}
  .brochure{max-width:none}
  .page{display:block!important;box-shadow:none;margin:0;transform:none;
        width:210mm;height:297mm;break-after:page;page-break-after:always;
        break-inside:avoid;page-break-inside:avoid}
  .page:last-child{break-after:auto;page-break-after:auto}
  .nav-bar,.lang{display:none}
}
"""
def img(name, w, alt=""):
    return f'<img src="/assets/img/{name}-{w}.jpg" alt="{alt}" loading="lazy" decoding="async" />'


# ---------------------------------------------------------------------------
# LE CONTENU.
#
# Les chiffres viennent du mandat Cimalpes, des releves de gestion locative
# 2025-2026 et du brief de production. Aucun n'est arrondi a la hausse :
# 173 719 € de recettes, pas « pres de 175 000 ». Une brochure qui gonfle un
# chiffre se fait reprendre a la premiere question.
# ---------------------------------------------------------------------------

NORMA = "2 400 000 €"
GILDA = "1 500 000 €"
TOTAL = "3 900 000 €"


def build():
    pages = []
    num = [0]

    def page(body, cls="", foot=True):
        num[0] += 1
        f = (f'<div class="brand-foot">CHALET 6511</div><div class="page-num">{num[0]:02d}</div>'
             if foot else "")
        active = " is-active" if num[0] == 1 else ""
        pages.append(
            f'<section class="page{(" " + cls) if cls else ""}{active}" data-page="{num[0]}">\n{body}\n{f}\n</section>')

    # 01 — Couverture
    page(f'''{img("norma-baie-neige", 1400)}
<div class="cover__c">
  <div class="cover__brand"><img src="/assets/brand/prodigio-blanc.png" alt="Prodigio" /><small>Immobilier d'exception</small></div>
  <div class="cover__title">
    <div class="cover__pill"><i></i>Les Deux Alpes · Alpe de Venosc · 1 650 m</div>
    <h1>Chalet 6511<em>aux Deux Alpes</em></h1>
    <p class="cover__sub">433 m² sur un terrain plat de 1 500 m², vue à 180° sur la Muzelle, sans aucun vis-à-vis. Un chalet, deux parties indépendantes.</p>
    <div class="cover__meta"><span>Dossier confidentiel · Document non contractuel</span></div>
  </div>
</div>''', "cover", foot=False)

    # 02 — Manifeste
    page(f'''<div class="manif__img">{img("norma-vue-balcon", 1400)}</div>
<div class="manif__c">
  <div class="eyebrow">Ce qu'on achète ici</div>
  <h2 class="h2">Une vue que personne <em>ne pourra jamais boucher.</em></h2>
  <p class="body">Le chalet est posé à l'extrémité sud des Deux Alpes, en position dominante, face au massif de la Muzelle. Cent quatre-vingts degrés de montagne, aucun vis-à-vis, et rien de constructible en face. C'est la seule chose, dans une station, qu'on ne peut ni ajouter ni rénover.</p>
  <div class="mstats"><div><strong>433 m²</strong><span>habitables</span></div><div><strong>1 500 m²</strong><span>de terrain plat</span></div><div><strong>180°</strong><span>de vue</span></div></div>
</div>''', "page--dark manif")

    # 03 — Les trois prix
    page(f'''<div class="eyebrow">Le mandat</div>
<h2 class="h2">Un chalet, deux parties, <em>trois façons de l'acheter.</em></h2><div class="rule"></div>
<p class="body" style="max-width:150mm">Norma et Gilda ne sont pas deux ailes d'une même maison. Deux entrées, deux cuisines équipées, deux salons avec cheminée, deux garages fermés. Dix mètres les séparent. On achète l'une, l'autre, ou les deux.</p>
<div class="stats" style="margin-top:6mm">
  <div><strong>{NORMA}</strong><span>Norma · 271 m² · 4 niveaux</span></div>
  <div><strong>{GILDA}</strong><span>Gilda · 163 m² · 3 niveaux</span></div>
  <div><strong>{TOTAL}</strong><span>L'ensemble · 433 m²</span></div>
</div>
<div class="h3" style="margin-top:7mm">Communs aux deux parties</div>
<ul class="checks">
  <li>Cheminées en pierre et fer forgé, dessinées pour ces pièces</li>
  <li>Cages d'escalier en fer forgé, forgées sur mesure</li>
  <li>Quatre terrasses, orientées est et ouest</li>
  <li>Deux garages couverts fermés et six places extérieures, derrière un portail</li>
  <li>Architecte : atelier Daniel Damian, Lyon · Charpente : les Chalets Verney, Oisans</li>
</ul>
<div class="photo" style="height:70mm;margin-top:6mm">{img("gilda-cuisine", 1400)}<span class="cap">La cuisine de Gilda. Celle de Norma est à dix mètres, dans l'autre partie.</span></div>
<p class="note" style="margin-top:3mm">Honoraires à la charge du vendeur. Frais de notaire classiques. DPE classe D : aucun blocage de mise en location avant l'échéance de 2034.</p>''')

    # 04 — Le lieu
    page(f'''<div class="eyebrow">L'emplacement</div>
<h2 class="h2">Alpe de Venosc, <em>en bout de station.</em></h2><div class="rule"></div>
<div class="cols"><p class="body">Le premier hameau de la vallée, d'anciens pâturages où subsistent de vieilles bâtisses en pierre. La chapelle Saint-Claude est à trois cents mètres. C'est le secteur le plus recherché des Deux Alpes, et le chalet y occupe une position dominante.</p><p class="body">Tout se fait à pied : la télécabine du Diable à trois cents mètres, le centre à trois cents mètres, le Jandri 3S à quatre cent cinquante. L'avenue de la Muzelle est un axe plat de deux kilomètres, avec plus de soixante-dix commerces et restaurants.</p></div>
<div class="photo" style="height:92mm;margin-top:4mm">{img("lieu-aerien-chalet", 1400)}</div>
<div class="cols" style="margin-top:4mm">
  <div class="photo" style="height:56mm">{img("lieu-aerien-station", 828)}<span class="cap">La station depuis le secteur</span></div>
  <div class="photo" style="height:56mm">{img("lieu-la-muzelle", 828)}<span class="cap">Le massif de la Muzelle, en face</span></div>
</div>''')

    # 05 — La station
    page(f'''<div class="eyebrow">La station</div>
<h2 class="h2">Une station <em>qui investit.</em></h2><div class="rule"></div>
<div class="stats">
  <div><strong>3 600 m</strong><span>le glacier, point culminant du domaine</span></div>
  <div><strong>17 min</strong><span>du centre au glacier, contre 40 avant</span></div>
  <div><strong>148 M€</strong><span>investis dans le seul Jandri 3S</span></div>
  <div><strong>7 mois</strong><span>de ski, du 28 novembre au 4 juillet</span></div>
</div>
<div class="cols" style="margin-top:6mm">
  <p class="body">Le domaine monte à trois mille six cents mètres sur glacier, quand la plupart des stations plafonnent bien plus bas. C'est l'argument de l'enneigement, et il vaut de plus en plus cher à mesure que les hivers deviennent incertains.</p>
  <p class="body">Le téléphérique Jandri 3S, en service depuis le 30 novembre 2024, relie 1 650 m à 3 200 m en dix-sept minutes contre quarante auparavant, avec un débit porté de 1 700 à 3 000 personnes par heure.</p>
</div>
<div class="h3" style="margin-top:6mm">Deux saisons, pas une</div>
<p class="body">Bike park, sentiers aux portes du Parc des Écrins, ski d'été sur le glacier. On skie encore début juillet quand les autres stations sont fermées depuis deux mois. C'est ce qui explique que le chalet travaille l'hiver comme l'été.</p>
<div class="photo" style="height:60mm;margin-top:6mm">{img("lieu-carte", 1400)}<span class="cap">Le domaine, entre l'Oisans et le parc des Écrins</span></div>''', "page--dark")

    # 06 — Norma, ouverture
    page(f'''<div class="lot-head"><div><div class="eyebrow">La partie principale</div><h2 class="h2">Norma</h2></div><div class="price">{NORMA}</div></div><div class="rule"></div>
<p class="body" style="max-width:150mm">Deux cent soixante et onze mètres carrés sur quatre niveaux. Une pièce de vie de soixante-huit mètres carrés d'un seul tenant, charpente ouverte au-dessus de la table, et la baie plein sud sur le massif.</p>
<div class="photo" style="height:112mm;margin-top:4mm">{img("norma-piece-de-vie", 1400)}<span class="cap">La pièce de vie, 68 m² d'un seul tenant</span></div>
<ul class="checks" style="margin-top:5mm">
  <li>Quatre chambres et un coin nuit, dont une suite avec hammam</li>
  <li>Salle de sport de 8,43 × 4,17 m avec espace de projection, et cave à vin</li>
  <li>Deux grandes terrasses, dont celle du salon-cuisine</li>
  <li>Buanderie, WC indépendants, garage fermé</li>
</ul>''')

    # 07 — Norma, le salon
    page(f'''<div class="eyebrow">Norma · le séjour</div>
<h2 class="h2">La cheminée n'a pas été achetée, <em>elle a été dessinée.</em></h2><div class="rule"></div>
<div class="photo" style="height:104mm">{img("norma-salon", 1400)}<span class="cap">Le salon, cheminée centrale</span></div>
<div class="cols" style="margin-top:4mm">
  <div class="photo" style="height:62mm">{img("norma-salle-a-manger", 828)}<span class="cap">La table, face à la vue</span></div>
  <div class="photo" style="height:62mm">{img("norma-cuisine", 828)}<span class="cap">La cuisine, ouverte sur le séjour</span></div>
</div>
<p class="body" style="margin-top:4mm">La cuisine est dedans, pas à côté : on cuisine sans tourner le dos à la montagne.</p>''')

    # 08 — Norma, l'escalier
    page(f'''<div class="eyebrow">Norma · la circulation</div>
<h2 class="h2">Forgé pièce par pièce, <em>pour ce chalet.</em></h2><div class="rule"></div>
<div class="cols">
  <div class="photo" style="height:145mm">{img("norma-escalier", 828)}<span class="cap">L'escalier en fer forgé</span></div>
  <div class="photo" style="height:145mm">{img("norma-mezzanine", 828)}<span class="cap">La mezzanine</span></div>
</div>
<p class="body" style="margin-top:5mm">Les cages d'escalier ont été forgées sur mesure. Ce n'est pas du catalogue, et c'est le genre de détail qui ne se refait pas.</p>
<p class="body">Le même parti pris court dans tout le chalet : le fer forgé des escaliers répond à celui des cheminées, dessiné pour ces pièces et pour aucune autre.</p>''', "page--dark")

    # 09 — Norma, les chambres
    page(f'''<div class="eyebrow">Norma · la nuit</div>
<h2 class="h2">La même vue, <em>allongé.</em></h2><div class="rule"></div>
<div class="photo" style="height:98mm">{img("norma-chambre-charpente", 1400)}<span class="cap">Chambre sous charpente, accès direct au balcon</span></div>
<div class="cols" style="margin-top:4mm">
  <div class="photo" style="height:64mm">{img("norma-salle-de-bain", 828)}<span class="cap">Salle de bain en ardoise</span></div>
  <div class="photo" style="height:64mm">{img("norma-salle-d-eau", 828)}<span class="cap">Salle d'eau, double vasque</span></div>
</div>''')

    # 10 — Norma, le bas et la terrasse
    page(f'''<div class="eyebrow">Norma · les niveaux bas</div>
<h2 class="h2">Un étage entier <em>pour autre chose.</em></h2><div class="rule"></div>
<div class="cols">
  <div class="photo" style="height:66mm">{img("norma-salle-de-sport", 828)}<span class="cap">La salle de sport, 8,43 × 4,17 m</span></div>
  <div class="photo" style="height:66mm">{img("norma-coin-montagne", 828)}<span class="cap">Le coin montagne, pour les enfants</span></div>
</div>
<p class="body" style="margin-top:4mm">Au dernier niveau : une salle de sport avec de quoi projeter un film sur le mur, un coin montagne avec sa propre salle d'eau, et la cave à vin.</p>
<div class="photo" style="height:88mm;margin-top:4mm">{img("norma-terrasse", 1400)}<span class="cap">La terrasse, pleine largeur, face au massif</span></div>''')

    # 11 — Gilda, ouverture
    page(f'''<div class="lot-head"><div><div class="eyebrow">La partie secondaire</div><h2 class="h2">Gilda</h2></div><div class="price">{GILDA}</div></div><div class="rule"></div>
<p class="body" style="max-width:150mm">Cent soixante-trois mètres carrés sur trois niveaux, avec sa propre entrée. On y retrouve tout, en plus petit : sa cuisine équipée ouverte, son salon de 46,85 m² avec sa cheminée en pierre, et le jardin dans le prolongement du séjour — on sort sans descendre une marche.</p>
<div class="photo" style="height:112mm;margin-top:4mm">{img("gilda-salon", 1400)}<span class="cap">Le salon de Gilda, cheminée en pierre</span></div>
<ul class="checks" style="margin-top:5mm">
  <li>Quatre chambres et un dortoir à lits superposés</li>
  <li>Une suite parentale, deux salles de bain</li>
  <li>Réserve de 29,65 m² au sous-sol, garage fermé de 17 m²</li>
  <li>Terrasses est pour les chambres</li>
</ul>''')

    # 12 — Gilda, la vie
    page(f'''<div class="eyebrow">Gilda · la vie de famille</div>
<h2 class="h2">Les enfants <em>ont leur étage.</em></h2><div class="rule"></div>
<div class="photo" style="height:96mm">{img("gilda-grande-table", 1400)}<span class="cap">La grande table, dans le prolongement du séjour</span></div>
<div class="cols" style="margin-top:4mm">
  <div class="photo" style="height:62mm">{img("gilda-chambre", 828)}<span class="cap">Chambre, exposition sud-est</span></div>
  <div class="photo" style="height:62mm">{img("gilda-dortoir", 828)}<span class="cap">Le dortoir</span></div>
</div>
<p class="body" style="margin-top:4mm">C'est la partie qui a été pensée pour la location, et elle s'y prête : une table de douze, un dortoir, et le jardin de plain-pied.</p>''', "page--dark")

    # 13 — Les plans
    page(f'''<div class="eyebrow">Les plans</div>
<h2 class="h2">Tous les niveaux, <em>relevés au Matterport.</em></h2><div class="rule"></div>
<div class="cols">
  <div class="photo plan" style="height:140mm">{img("plan-etage-1", 828)}<span class="cap">Un niveau de Norma</span></div>
  <div class="photo plan" style="height:140mm">{img("plan-etage-2", 828)}<span class="cap">Un niveau de Gilda</span></div>
</div>
<div class="h3" style="margin-top:6mm">Remis sur demande</div>
<ul class="checks">
  <li>Les plans cotés de tous les niveaux, des deux parties</li>
  <li>Les plans de façades et le dossier de diagnostics complet</li>
  <li>La visite virtuelle Matterport, niveau par niveau</li>
</ul>
<p class="note" style="margin-top:4mm">Surfaces indicatives, les documents du notaire font foi.</p>''')

    # 14 — Le locatif
    page(f'''<div class="eyebrow">Ce qu'il a rapporté</div>
<h2 class="h2">173 719 € de recettes, <em>sur le dernier exercice.</em></h2><div class="rule"></div>
<p class="body" style="max-width:150mm">Relevés de gestion Cimalpes, exercice du 1<sup>er</sup> octobre 2025 au 30 septembre 2026. Ce sont des chiffres réalisés, pas une projection.</p>
<div class="sim" style="margin-top:5mm">
  <div><span>Norma — recettes</span><strong>98 065 €</strong></div>
  <div><span>Gilda — recettes</span><strong>75 654 €</strong></div>
  <div><span>Dépenses des deux parties</span><strong>87 317 €</strong></div>
  <div class="tot"><span>Net sur l'exercice</span><strong>86 402 €</strong></div>
</div>
<div class="h3" style="margin-top:6mm">Deux saisons, pas une</div>
<div class="cols">
  <p class="body">Ces recettes se font sur deux périodes. L'hiver, de fin novembre à début juillet, sur un domaine qui monte au glacier. L'été, sur le bike park et les sentiers aux portes des Écrins.</p>
  <p class="body">C'est ce qui distingue le chalet d'un bien de station classique : il ne travaille pas quatre mois, il travaille sur deux saisons, et les relevés le montrent.</p>
</div>
<div class="h3" style="margin-top:6mm">Pleine propriété, liberté d'usage</div>
<p class="body">Le bien est en pleine propriété, sans aucune obligation de mise en location. Vous l'occupez quand vous voulez, vous le louez si vous voulez, ou pas du tout. Le chalet travaille déjà, et une société de gestion s'en occupe sur place.</p>
<p class="note" style="margin-top:4mm">Frais de notaire classiques. Le bien n'est pas neuf : il n'ouvre droit à aucun dispositif fiscal particulier.</p>''')

    # 15 — Final
    page(f'''<div class="final">
  <div class="eyebrow">Pour aller plus loin</div>
  <h2 class="h2">Le dossier complet, <em>et une visite.</em></h2>
  <p class="body" style="max-width:140mm;margin-top:3mm">Les plans détaillés des six niveaux, les diagnostics, les relevés de gestion locative et les surfaces exactes sont remis sur demande. La visite se fait sur place, ou à distance.</p>
  <div class="stats" style="margin-top:7mm">
    <div><strong>{NORMA}</strong><span>Norma</span></div>
    <div><strong>{GILDA}</strong><span>Gilda</span></div>
    <div><strong>{TOTAL}</strong><span>L'ensemble</span></div>
  </div>
  <p class="final__legal" style="margin-top:9mm">Chalet réf. 6511, Alpe de Venosc, 38860 Les Deux Alpes. Mandat Cimalpes, commercialisation Prodigio. Document non contractuel, établi à partir des pièces du mandat. Les surfaces, diagnostics et plans cotés remis par le notaire font foi. Photographies Cimalpes.</p>
</div>''', "page--dark", foot=False)

    nav = ('<nav class="nav-bar" aria-label="Pages du dossier">'
           '<button id="prec" class="nav-btn" aria-label="Page precedente">&#8249;</button>'
           '<span class="nav-counter" id="compteur">01 / 15</span>'
           '<button id="suiv" class="nav-btn" aria-label="Page suivante">&#8250;</button>'
           '<span class="nav-dots" id="points"></span>'
           '<a class="nav-btn" href="#" id="imprimer">Imprimer / PDF</a></nav>')

    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Chalet 6511 — Les Deux Alpes — Dossier du bien</title>
<meta name="description" content="Chalet de 433 m2 a l'Alpe de Venosc, Les Deux Alpes. Deux parties independantes, vendables separement. Vue a 180 degres sur la Muzelle." />
<meta name="robots" content="noindex, nofollow" />
<link rel="icon" href="/assets/favicon.svg" />
<style>{CSS_BODY}</style></head>
<body><div class="brochure">{"".join(pages)}</div>{nav}
<script>{JS}</script></body></html>'''


JS = r"""
(() => {
  const pages = document.querySelectorAll('.page');
  const total = pages.length;
  const prec = document.getElementById('prec'), suiv = document.getElementById('suiv');
  const compteur = document.getElementById('compteur'), zone = document.getElementById('points');
  let courante = 1;
  for (let i = 1; i <= total; i++) {
    const p = document.createElement('button');
    p.className = 'dot' + (i === 1 ? ' is-active' : ''); p.type = 'button';
    p.setAttribute('aria-label', 'Page ' + i);
    p.addEventListener('click', () => aller(i)); zone.appendChild(p);
  }
  const points = zone.querySelectorAll('.dot');
  const d2 = n => String(n).padStart(2, '0');
  const aller = n => {
    if (n < 1 || n > total) return;
    pages.forEach((p, i) => p.classList.toggle('is-active', i + 1 === n));
    points.forEach((p, i) => p.classList.toggle('is-active', i + 1 === n));
    compteur.textContent = d2(n) + ' / ' + d2(total);
    prec.disabled = n === 1; suiv.disabled = n === total; courante = n;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };
  prec.addEventListener('click', () => aller(courante - 1));
  suiv.addEventListener('click', () => aller(courante + 1));
  document.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') { e.preventDefault(); aller(courante - 1); }
    if (e.key === 'ArrowRight') { e.preventDefault(); aller(courante + 1); }
  });
  document.getElementById('imprimer').addEventListener('click', e => { e.preventDefault(); window.print(); });
  aller(1);
})();
"""

if __name__ == "__main__":
    CSS_BODY = CSS.split('"""')[0] if False else None
    import re as _re
    CSS_BODY = CSS
    out = ROOT / "brochure"
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(build(), encoding="utf-8")
    print("brochure/index.html ecrit :", (out / "index.html").stat().st_size, "octets")
