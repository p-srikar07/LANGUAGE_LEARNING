# Polyglot Challenge: German-English Vocabulary Quiz

An interactive, terminal-based language learning utility written in Python. This script serves as a flashcard quiz system to help users practice basic German-to-English and English-to-German vocabulary. It dynamically shuffles entries and smartly handles multi-meaning answers to provide a robust learning tool.

---

## 🚀 Features

* **Comprehensive Vocabulary**: Includes over 100 essential core German vocabulary words covering pronouns, nouns, verbs, adjectives, and daily conversational phrases.
* **Dual Quiz Modes**:
  1. **German to English**: Translates German prompt words into English.
  2. **English to German**: Translates English prompt phrases back to German.
* **Dynamic Randomization**: Uses random shuffling algorithms so that no two quiz sessions present questions in the same sequence.
* **Smart Matching Engine**: Splits multiple correct English meanings (separated by `/`) so if a word has multiple translations (e.g., `"essen": "food / to eat"`), the program accepts either valid answer.
* **Real-time Scoring**: Provides instantaneous feedback on user performance and tallies overall scores at completion.

---

## 🛠️ Technical Stack & Implementation

* **Language**: Python 3.x
* **Core Modules**: `random` (built-in module used for array shuffling)
* **Data Structures**: Standard Python dictionary (`dict`) mapping for structural key-value storage.
* **String Handling**: Automatic case insensitivity mapping via `.lower()` and trailing white space clearing using `.strip()`.

---

## 📋 Code Architecture

The underlying architecture relies on a master key-value dataset layout mapping German to English definitions:

```python
german_words = {
    "ich": "I",
    "du": "you (informal)",
    "bitte": "please / you're welcome",
    "essen": "food / to eat",
    # ... over 100+ words
}
