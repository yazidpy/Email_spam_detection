# Email Spam Detection

Un projet de détection de spam d'e-mails utilisant le Machine Learning avec une interface web Flask.

## 📋 Description

Ce projet implémente un système de classification d'e-mails pour détecter les spams. Il utilise un modèle de régression logistique entraîné sur un jeu de données de 5572 e-mails, avec une précision de 97.7% sur les données de test.

## 🏗️ Architecture

- **`Email_spam_detection.ipynb`**: Notebook Jupyter pour l'entraînement du modèle
- **`spam_detector.py`**: Module Python pour la prédiction
- **`app.py`**: Application web Flask
- **`models/spam_detector.joblib`**: Modèle entraîné sauvegardé
- **`templates/index.html`**: Interface web
- **`static/`**: Fichiers CSS et JavaScript

## 🚀 Installation

1. Clonez le repository :
```bash
git clone <repository-url>
cd email_spam_detection
```

2. Installez les dépendances :
```bash
pip install -r requirements.txt
```

## 📊 Entraînement du Modèle

Le modèle est déjà entraîné et sauvegardé dans `models/spam_detector.joblib`. Pour le ré-entraîner :

1. Ouvrez `Email_spam_detection.ipynb` dans Jupyter
2. Exécutez toutes les cellules
3. Le modèle sera sauvegardé automatiquement

**Performance du modèle :**
- Précision entraînement : 97.3%
- Précision test : 97.8%
- Dataset : 5572 e-mails (4825 ham, 747 spam)

## 🌐 Utilisation

### Interface Web

1. Démarrez l'application web :
```bash
python app.py
```

2. Ouvrez votre navigateur à `http://127.0.0.1:8000`

3. Saisissez un e-mail dans le formulaire et cliquez sur "Analyser"

### Utilisation Programmative

```python
from spam_detector import SpamDetector
from pathlib import Path

# Charger le détecteur
detector = SpamDetector(Path("models/spam_detector.joblib"))

# Faire une prédiction
result = detector.predict("Free entry in 2 a wkly comp to win FA Cup final!")
print(f"Label: {result.label}")  # spam ou ham
print(f"Confiance: {result.confidence}")  # score de confiance
```


## 📈 Caractéristiques Techniques

- **Algorithme** : Régression Logistique
- **Vectorisation** : TF-IDF
- **Prétraitement** : Minuscules, stop words anglais
- **Framework Web** : Flask
- **Sauvegarde modèle** : Joblib

## 📁 Structure des Fichiers

```
email_spam_detection/
├── Email_spam_detection.ipynb  # Notebook d'entraînement
├── app.py                      # Application Flask
├── spam_detector.py            # Module de prédiction
├── requirements.txt            # Dépendances Python
├── mail_data.csv              # Dataset d'entraînement
├── models/
│   └── spam_detector.joblib   # Modèle sauvegardé
├── templates/
│   └── index.html             # Interface web
├── static/
│   ├── styles.css             # Styles
│   └── app.js                 # JavaScript
└── README.md                  # Ce fichier
```

## 🔧 Dépendances

- pandas >= 2.0
- scikit-learn >= 1.2
- joblib >= 1.3
- flask >= 2.3
- jinja2 >= 3.1

## 💡 Notes

- Le modèle est optimisé pour les e-mails en anglais
- L'interface web fonctionne sur le port 8000 par défaut
- Le modèle retourne "spam" ou "ham" avec un score de confiance
- Les e-mails vides retournent "unknown"
