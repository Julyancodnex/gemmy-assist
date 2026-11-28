# 🎙️ Assistant Vocal IA avec Gemini

Un assistant vocal conversationnel développé en Python qui utilise l'API Google Gemini pour la génération de réponses et la synthèse vocale (TTS), couplé à la reconnaissance vocale (STT) pour une interaction fluide à la voix.

## ✨ Fonctionnalités

* **Reconnaissance vocale (STT) :** Écoute via le microphone avec ajustement automatique au bruit ambiant et transcription en français via Google Speech Recognition.
* **Intelligence Artificielle :** Génère des réponses concises et naturelles en français grâce au modèle `gemini-3.5-flash-lite`.
* **Synthèse vocale (TTS) :** Convertit les réponses textuelles en fichiers audio `.wav` haute qualité grâce au modèle `gemini-3.8-flash-lite-tts` (voix *Fola*).
* **Lecture audio intégrée :** Restitution sonore immédiate des réponses via `pygame`.
* **Commande d'arrêt :** Dites simplement *"au revoir"* pour quitter proprement l'application.

## 🗂️ Structure du projet

* `chat.py` : Point d'entrée principal de l'application. Gère la boucle de conversation et communique avec le modèle de langage Gemini.
* `stt.py` : Module de *Speech-to-Text* (voix vers texte) gérant le microphone et la transcription.
* `tts.py` : Module de *Text-to-Speech* (texte vers voix) générant l'audio via Gemini et assurant la lecture avec `pygame`.

## 🛠️ Prérequis et Installation

### 1. Prérequis système
Assurez-vous d'avoir **Python 3.10+** installé sur votre machine, ainsi qu'un microphone fonctionnel.

### 2. Installation des dépendances
Installez les bibliothèques Python nécessaires avec la commande suivante :

```bash
pip install google-genai SpeechRecognition pygame pyaudio
```

*(Note : L'installation de `pyaudio` est requise par `SpeechRecognition` pour accéder au microphone. Sous Linux/macOS, vous devrez peut-être installer `portaudio` au préalable).*

## ⚙️ Configuration

1. Récupérez une clé API sur [Google AI Studio](https://aistudio.google.com/).
2. Configurez votre clé API :
   * **Option recommandée (variable d'environnement) :**
     ```bash
     export GEMINI_API_KEY="votre_cle_api_ici"
     ```
     *(Sur Windows PowerShell : `$env:GEMINI_API_KEY="votre_cle_api_ici"`)*
   * **Option directe dans le code :** Remplacez `'YOUR_API_KEY'` par votre véritable clé dans `chat.py` et `tts.py`.

## 🚀 Utilisation

Veillez à laisser tous les fichiers dans le même dossier, lancez simplement le script principal :

```bash
python chat.py
```

1. Patientez pendant l'ajustement au bruit ambiant (1 seconde).
2. Dès que `"Parlez maintenant..."` s'affiche dans la console, posez votre question à voix haute.
3. L'assistant vous répondra à l'écrit et à l'oral.
4. Pour arrêter le programme, prononcez : **"au revoir"**.
