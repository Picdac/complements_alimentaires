from flask import Flask, render_template, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Notre catalogue de compléments alimentaires avec leurs vidéos respectives
COMPLEMENTS = [
    {
        "id": "omega3",
        "nom": "Oméga-3",
        "categorie": "Acides gras",
        "bienfaits": "Soutient la fonction cardiaque, le développement du cerveau et aide à réduire les inflammations.",
        "sources": "Huile de poisson, graines de lin, graines de chia, noix",
        "video": "https://www.youtube-nocookie.com/embed/qhKr3W8wAps"  
    },
    {
        "id": "vitamined",
        "nom": "Vitamine D3",
        "categorie": "Vitamines",
        "bienfaits": "Essentielle pour renforcer le système immunitaire et optimiser la fixation du calcium sur les os.",
        "sources": "Exposition contrôlée au soleil, poissons gras, jaunes d'œufs",
        "video": "https://www.youtube-nocookie.com/embed/g8fV7N65Ff8"  
    },
    {
        "id": "magnesium",
        "nom": "Magnésium Bisglycinate",
        "categorie": "Minéraux",
        "bienfaits": "Contribue à réduire la fatigue, améliore la qualité du sommeil et aide à la relaxation musculaire.",
        "sources": "Chocolat noir, amandes, épinards, eaux minérales magnésiennes",
        "video": "https://www.youtube-nocookie.com/embed/9BqF6h1eKxM"  
    }
]

@app.route('/')
def index():
    # Sélectionne automatiquement un complément phare selon le mois en cours
    index_mois = (datetime.now().month - 1) % len(COMPLEMENTS)
    complement_du_mois = COMPLEMENTS[index_mois]
    
    # On passe directement la liste locale au template HTML
    return render_template('index.html', complets=COMPLEMENTS, complement_du_mois=complement_du_mois)

@app.route('/complement/<id_complement>')
def detail_complement(id_complement):
    # Recherche du complément correspondant à l'ID
    complement = next((c for c in COMPLEMENTS if c['id'] == id_complement), None)
    if not complement:
        return redirect(url_for('page_not_found'))
    return render_template('complement.html', complement=complement)

@app.errorhandler(404)
def page_not_found(error):
    return render_template('erreur_404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)