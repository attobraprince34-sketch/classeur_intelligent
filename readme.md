# 📂 Classeur de Fichiers Intelligent avec Gemini

Ce projet utilise l'API Gemini de Google pour analyser automatiquement des documents (PDF, PNG, JPG, JPEG) et les classer dans des dossiers en fonction de leur contenu.

## Fonctionnalités

* Analyse automatique des documents avec Gemini.
* Classification dans les catégories suivantes :

  * Facture
  * Contrat
  * CV
  * Autre
* Création automatique des dossiers de destination.
* Déplacement des fichiers vers le dossier correspondant.

---

## Prérequis

* Python 3.10 ou supérieur
* Une clé API Gemini

## Installation

### 1. Cloner le projet

```bash
git clone <url-du-projet>
cd classeur_de_fchier
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv
```

### 3. Activer l'environnement virtuel

#### Windows (PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 4. Installer les dépendances

```bash
pip install google-genai python-dotenv
```

---

## Configuration

Créer un fichier `.env` à la racine du projet :

```env
GEMINI_API_KEY=VOTRE_CLE_API
```

Remplacez `VOTRE_CLE_API` par votre clé obtenue sur Google AI Studio.

---

## Structure du projet

```text
classeur_de_fchier/
│
├── app.py
├── .env
├── venv/
│
├── documents/
│   ├── document1.pdf
│   ├── document2.jpg
│
└── document_organise/
    ├── Facture/
    ├── Contrat/
    ├── CV/
    └── Autre/
```

---

## Utilisation

Lancer le programme :

```bash
python app.py
```

Pour chaque document analysé :

1. Le fichier est envoyé à Gemini.
2. Gemini détermine sa catégorie.
3. Le dossier correspondant est créé automatiquement si nécessaire.
4. Le fichier est déplacé vers ce dossier.

Exemple :

```text
Analyse du fichier: facture_mars.pdf...
→ Réussi ! déplacé dans 'Facture'
```

---

## Catégories disponibles

Le modèle Gemini peut uniquement répondre par l'une des catégories suivantes :

* Facture
* Contrat
* CV
* Autre

Toute réponse différente est automatiquement convertie en `Autre`.

---

## Sécurité

⚠️ Ne jamais publier votre fichier `.env` ou votre clé API sur GitHub.

Ajoutez un fichier `.gitignore` :

```gitignore
.env
venv/
__pycache__/
document_organise/
```

---

## Technologies utilisées

* Python
* Google Gemini API
* Google GenAI SDK
* Python Standard Library (`os`, `shutil`)

---

## Auteur

Projet réalisé par ATTOBRA PRINCE.
