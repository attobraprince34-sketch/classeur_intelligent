import os
import shutil
from google import genai
from google.genai import types

#initialisation du client Gemini (il recupère automatiquement la clé GEMINI_API_KEY)
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print(f"GEMINI_API_KEY= {os.getenv("GEMINI_API_KEY")}")

def trier_document_avec_gemini(chemin_fichier):
    
    print(f"Analyse du fichier: {os.path.basename(chemin_fichier)}...")

    #telechargement du fichier sur l'API GEINI (gere PDF , PNG, JPG, JPEG)

    fichier_gemini = client.files.upload(file=chemin_fichier)

    # Definition des consignes et des categories autorisées 
    categories_possibles = ["Facture", "Contrat", "CV", "Autre"]

    prompt = f"""
     Tu es un gestionnaire de documents intelligent.
     Analyse le document fourni et determine sa catégorie parmi cette liste uniquemement:  {categories_possibles}
    Réponds exclusivement par le nom de la categorie choisie , en un seul mot .Aucun autre texte.

"""
    
    response = client.models.generate_content(
        model = 'gemini-2.5-flash',
        contents=[fichier_gemini, prompt],
        config=types.GenerateContentConfig(
            response_mine_type="text/plain",
            temperature=0.0
        )

    )
    categorie = response.text.strip()

    if categorie not in categories_possibles:
        categorie= "Autre"

        dossier_destination = f"./document_organise/{categorie}"
        os.makedirs(dossier_destination, exist_ok=True)
        nom_fichier = os.path.basename(chemin_fichier)
        chemin_destination = os.path.join(dossier_destination)

        shutil.move(chemin_fichier, chemin_destination)
        print(f"-> Réussi ! deplacé dans  '{categorie}'\n")

        client.files.delete(name=fichier_gemini.name)

