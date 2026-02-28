# 🛒 Buywise

**Team:** Alpha Force (Team name)
Sufaira
Alina
## 📌 Project Overview

Online Shopping Quality Analyzer (OSQA) is a lightweight web-based application that analyzes product quality, detects suspicious reviews, and evaluates whether a product is worth its price.

This prototype version uses rule-based logic instead of AI models, making it suitable for low-spec systems.

---

## 🎯 Problem Statement

Many users receive fake or low-quality products from online shopping platforms. It is difficult to identify:

- Fake reviews
- Poor quality products
- Overpriced items

This system helps analyze product details and reviews to provide a quality assessment.

---

## 💡 Solution

The application:

- Accepts product details (name, price, rating, reviews)
- Performs rule-based sentiment analysis
- Detects repeated or suspicious reviews
- Calculates:
  - Quality Score
  - Fake Probability
  - Value for Money

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | HTML, CSS |
| Backend | Python, Flask |
| Database | Not required (Prototype version) |

---

## ⚙️ How It Works

1. **User enters:**
   - Product name
   - Price
   - Rating
   - Reviews (one per line)

2. **The system:**
   - Counts positive and negative words
   - Detects repeated reviews
   - Applies rule-based scoring

3. **The result page displays:**
   - Quality Score
   - Fake Probability (Low / Medium / High)
   - Value for Money Status

---

## 📂 Project Structure

```
product-analyzer/
│
├── app.py
├── templates/
│   ├── index.html
│   └── result.html
├── static/
│   └── style.css
└── README.md
```

---

## ▶️ How To Run The Project

### Step 1: Install Python

Make sure Python 3.x is installed. Check using:

```bash
python --version
```

### Step 2: Install Flask

```bash
python -m pip install flask
```

### Step 3: Run The Application

Inside the project folder:

```bash
python app.py
```

### Step 4: Open In Browser

```
http://127.0.0.1:5000
```

---

## 🔍 Features

- ✅ Lightweight — No AI models required
- ✅ Works on low-spec systems
- ✅ Rule-based fake review detection
- ✅ Simple and clean interface
- ✅ Beginner-friendly implementation

---

## 🚀 Future Enhancements

- AI-based fake review detection
- Price comparison feature
- Database integration
- User login system
- Graphical analysis using charts
- Deployment to cloud platform

---

## 👨‍💻 Developed By

**Team Alpha Force** — mnemm

---

## 📄 License

This project is developed for academic and educational purposes.
