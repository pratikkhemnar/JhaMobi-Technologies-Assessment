# 🤖 AI Chatbot + Text Classifier — JhaMobi Technologies Assessment

A simple AI project built in Python for the JhaMobi Technologies internship selection process. It includes two components:

1. **Rule-based Chatbot** (`chatbot.py`) — takes user input, classifies intent, and returns relevant responses
2. **Text Classifier** (`text_classifier.py`) — uses TF-IDF + Naive Bayes to classify sentiment (positive/negative/neutral)

---

## 📁 Project Structure

```
jhamobi-chatbot/
│
├── chatbot.py            # Intent-based conversational chatbot
├── text_classifier.py    # Sentiment classifier using scikit-learn
├── requirements.txt      # Dependencies
└── README.md
```

---

## 🚀 How to Run

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Chatbot

```bash
python chatbot.py
```

**Example interaction:**
```
You: hello
ChatBot: Hey! How can I help you today?

You: what time is it
ChatBot: The current time is 03:45 PM.

You: tell me a joke
ChatBot: Why do programmers prefer dark mode? Because light attracts bugs! 😄
```

### 3. Run the Text Classifier

```bash
python text_classifier.py
```

**Example:**
```
Enter text: I love this, it works perfectly!
  Predicted: POSITIVE
  Confidence: {'negative': 2.1, 'neutral': 8.4, 'positive': 89.5}
```

---

## 🛠️ Libraries Used

| Library | Purpose |
|---|---|
| `Python` (built-in) | Core logic, regex, datetime |
| `scikit-learn` | TF-IDF vectorizer, Naive Bayes classifier, train/test split, metrics |
| `NumPy` | Underlying array operations (used by sklearn internally) |
| `pandas` | Can be used to load datasets from CSV (used in real projects) |

---

## 💡 How It Works

### Chatbot (`chatbot.py`)
- Uses a hand-crafted **intent dictionary** with patterns and responses
- User input is preprocessed (lowercased, punctuation removed)
- **Keyword matching** checks if any known pattern is present in the input
- A random response is selected from the matched intent
- Some responses are **dynamic** (e.g., actual current time/date fetched via `datetime`)

### Text Classifier (`text_classifier.py`)
- Training data: 30 labeled sentences (positive/negative/neutral)
- **TF-IDF** converts text to numerical feature vectors (unigrams + bigrams)
- **Multinomial Naive Bayes** is trained on these vectors
- Model outputs the predicted label + confidence scores for all classes

---

## 📌 Question Answers (Assessment)

**Q2 — Libraries used:**
- ✅ Python
- ✅ NumPy (via scikit-learn)
- ✅ scikit-learn (TF-IDF, Naive Bayes, train_test_split, metrics)
- ✅ pandas (familiar with it; used in other projects for CSV handling)
- 🔲 TensorFlow / PyTorch (not used here, but have used TensorFlow in final year project)
- 🔲 OpenAI API (not used here)

**Q3 — ChatGPT / OpenAI API / LangChain / Vector DBs / RAG:**
- I have used **ChatGPT** as a coding assistant and for learning.
- In my final year project **FaceVision** (FastAPI + Flutter), I integrated an AI pipeline using Python and deep learning models (OpenCV DNN for face detection, age/gender prediction, image colorization).
- I built **DrugSure** — a Flutter + Firebase medicine e-commerce app with a **Dialogflow chatbot** integration, which is an NLU-based conversational AI.
- I have theoretical knowledge of **RAG (Retrieval-Augmented Generation)** and **vector databases** like FAISS and Pinecone, and I'm actively exploring LangChain.

---

## 👨‍💻 About Me

**Pratik** — Final Year Computer Engineering Student  
K.J. College of Engineering and Management Research, Pune (SPPU)  
SGPA: 9.40  


*Built for JhaMobi Technologies 6-Month AI Internship Assessment*
