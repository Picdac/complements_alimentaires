from flask import Flask, render_template, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Base de données enrichie avec images
COMPLEMENTS = [
    {
        "id": "omega3",
        "nom": "Oméga-3 (EPA/DHA)",
        "categorie": "Acides gras",
        "bienfaits": "Soutient la fonction cardiaque, optimise la neuroprotection (mémoire, concentration) et aide à réguler les processus inflammatoires de l'organisme.",
        "sources": "Huiles de poissons sauvages (anchois, sardines), huile de krill, micro-algues.",
        "video": "https://www.youtube-nocookie.com/embed/qhKr3W8wAps",
        "image": "https://images.unsplash.com/photo-1464965911861-746a04b4bca6?auto=format&fit=crop&w=600&q=80"  # Huile de poisson / capsules dorées
    },
    {
        "id": "vitamined",
        "nom": "Vitamine D3 + K2",
        "categorie": "Vitamines",
        "bienfaits": "Cruciale pour l'activation des défenses immunitaires. L'association avec la K2 garantit une calcification optimale des os en évitant les dépôts artériels.",
        "sources": "Synthèse cutanée via l'exposition solaire, lanoline (laine de mouton), lichen boréal.",
        "video": "https://www.youtube-nocookie.com/embed/g8fV7N65Ff8",
        "image": "https://images.unsplash.com/photo-1550572017-edd951b55104?auto=format&fit=crop&w=600&q=80"  # Pilulier de vitamines épuré
    },
    {
        "id": "magnesium",
        "nom": "Magnésium Bisglycinate",
        "categorie": "Minéraux",
        "bienfaits": "Haute biodisponibilité sans inconfort digestif. Régule le système nerveux, réduit les spasmes musculaires (crampes) et améliore la structure du sommeil.",
        "sources": "Eaux minérales denses, cacao pur, oléagineux (amandes, noix).",
        "video": "https://www.youtube-nocookie.com/embed/9BqF6h1eKxM",
        "image": "https://images.unsplash.com/photo-1616671285412-83e332152862?auto=format&fit=crop&w=600&q=80"  # Compléments minéraux bien-être
    },
    {
        "id": "creatine",
        "nom": "Créatine Monohydrate",
        "categorie": "Acides aminés",
        "bienfaits": "Augmente la resynthèse de l'ATP pour l'effort explosif, améliore la récupération musculaire et présente des effets bénéfiques sur la clarté cognitive.",
        "sources": "Viande rouge, poissons gras (hareng, saumon), synthèse endogène faible.",
        "video": "https://www.youtube-nocookie.com/embed/qhKr3W8wAps",
        "image": "https://images.unsplash.com/photo-1517838277536-f5f99be501cd?auto=format&fit=crop&w=600&q=80"  # Nutrition sportive / performance
    },
    {
        "id": "ashwagandha",
        "nom": "Ashwagandha (KSM-66)",
        "categorie": "Plantes adaptogènes",
        "bienfaits": "Plante médicinale majeure qui aide l'organisme à moduler sa réponse au stress en régulant activement les pics de cortisol (hormone du stress).",
        "sources": "Racines d'Withania somnifera d'origine indienne.",
        "video": "https://www.youtube-nocookie.com/embed/g8fV7N65Ff8",
        "image": "https://images.unsplash.com/photo-1502082553048-f009c37129b9?auto=format&fit=crop&w=600&q=80"  # Racines et herboristerie naturelle
    },
    {
        "id": "lionsmane",
        "nom": "Lion's Mane (Hericium)",
        "categorie": "Champignons médicaux",
        "bienfaits": "Stimule le facteur de croissance nerveuse (NGF). Utilisé pour booster la plasticité cérébrale, la concentration intense et la santé du microbiote.",
        "sources": "Champignon lignivore poussant sur les troncs de feuillus.",
        "video": "https://www.youtube-nocookie.com/embed/9BqF6h1eKxM",
        "image": "https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?auto=format&fit=crop&w=600&q=80"  # Champignons macro/botanique
    },
    {
        "id": "melatonine",
        "nom": "Mélatonine",
        "categorie": "Hormones / Sommeil",
        "bienfaits": "Chrono-régulateur puissant qui réduit le temps d'endormissement, atténue les effets du décalage horaire (jet-lag) et améliore la profondeur du repos cyclique.",
        "sources": "Sécrétion pinéale naturelle, extraits végétaux de phytomélatonine.",
        "video": "https://www.youtube-nocookie.com/embed/qhKr3W8wAps",
        "image": "https://images.unsplash.com/photo-1511556532299-8f662fc26c06?auto=format&fit=crop&w=600&q=80"  # Nuit / Sommeil reposant
    },
    {
        "id": "zinc",
        "nom": "Zinc Bisglycinate",
        "categorie": "Minéraux",
        "bienfaits": "Cofacteur enzymatique majeur pour la synthèse d'hormones, la régulation du système immunitaire et le maintien d'une peau saine (anti-acné).",
        "sources": "Huîtres, fruits de mer, graines de courge, viandes rouges.",
        "video": "https://www.youtube-nocookie.com/embed/g8fV7N65Ff8",
        "image": "https://images.unsplash.com/photo-1626847037657-fd3622613ce3?auto=format&fit=crop&w=600&q=80"  # Soin de la peau / gélules beauté naturelles
    },
    {
        "id": "rhodiola",
        "nom": "Rhodiola Rosea",
        "categorie": "Plantes adaptogènes",
        "bienfaits": "Améliore la résistance à la fatigue physique et mentale en période de surmenage, tout en soutenant la clarté d'esprit et l'humeur.",
        "sources": "Racines de Rhodiola récoltées dans les régions froides et montagneuses.",
        "video": "https://www.youtube-nocookie.com/embed/9BqF6h1eKxM",
        "image": "https://images.unsplash.com/photo-1514733670139-4d87a1941d55?auto=format&fit=crop&w=600&q=80"  # Énergie végétale / vitalité
    }
]

@app.route('/')
def index():
    index_mois = (datetime.now().month - 1) % len(COMPLEMENTS)
    complement_du_mois = COMPLEMENTS[index_mois]
    return render_template('index.html', complets=COMPLEMENTS, complement_du_mois=complement_du_mois)

@app.route('/complement/<id_complement>')
def detail_complement(id_complement):
    complement = next((c for c in COMPLEMENTS if c['id'] == id_complement), None)
    if not complement:
        return redirect(url_for('page_not_found'))
    return render_template('complement.html', complement=complement)

@app.errorhandler(404)
def page_not_found(error):
    return render_template('erreur_404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
