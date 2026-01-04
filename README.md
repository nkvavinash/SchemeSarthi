# 🇮🇳 Government Scheme Eligibility & Awareness Engine (Python)

## 📌 Overview

The **Government Scheme Eligibility & Awareness Engine** is a Python-based system that helps Indian citizens identify **eligible government welfare schemes** based on their personal, economic, and regional details.

Unlike existing portals, this project provides:

* **Personalized eligibility checks**
* **Explainable reasons for rejection**
* **Document checklist**
* **Approval probability prediction (ML)**
* **Multilingual support (Hindi-ready)**

This solution addresses a **major gap** in India’s welfare delivery ecosystem where schemes exist but **awareness and accessibility are poor**.

---

## 🎯 Problem Statement

* Welfare schemes are scattered across ministries and websites
* Citizens don’t know **which schemes they qualify for**
* Existing portals are complex, English-heavy, and non-personalized
* No system predicts **approval likelihood** or explains rejection

📉 Result: **Low adoption, high rejection, misuse of benefits**

---

## ✅ Solution

This engine:

1. Collects basic citizen details
2. Applies a **rule-based eligibility engine**
3. Returns:

   * Eligible schemes
   * Not-eligible schemes with reasons
   * Required documents
   * Approval probability (ML model)
4. Exposes results via **FastAPI REST APIs**

---

## 🧠 Key Features

* 🔍 Rule-based eligibility engine (JSON-driven)
* 📄 Document checklist per scheme
* 📊 Explainable eligibility & rejection reasons
* 🤖 Machine Learning approval probability
* 🌐 FastAPI backend
* 🗣️ Hindi language support (extendable)
* 🧩 Easily extendable for states, caste, disability, occupation

---

## 🏗️ System Architecture

```
User Input
   ↓
Eligibility Rule Engine (Python)
   ↓
Scheme Recommendation + Reasons
   ↓
ML Approval Probability
   ↓
FastAPI Response (JSON)
```

---

## 🛠️ Tech Stack

| Layer           | Technology          |
| --------------- | ------------------- |
| Backend         | Python              |
| API             | FastAPI             |
| Rules Engine    | JSON + Python       |
| ML              | Scikit-learn        |
| Data Processing | Pandas              |
| Database        | JSON / SQLite       |
| Language        | googletrans (Hindi) |

---

## 📂 Project Structure

```
gov-scheme-engine/
│
├── schemes.json              # Scheme rules & documents
├── eligibility.py            # Rule-based engine
├── main.py                   # FastAPI application
├── translator.py             # Language translation
├── ml_model.py               # ML training script
├── training.csv              # ML dataset
├── approval_model.pkl        # Trained model
└── README.md
```

---

## 📥 Sample Input

```json
{
  "age": 32,
  "income": 180000,
  "gender": "female",
  "state": "Bihar",
  "house_owner": false
}
```

---

## 📤 Sample Output

```json
{
  "eligible_schemes": [
    {
      "scheme": "Pradhan Mantri Awas Yojana",
      "documents": ["Aadhaar Card", "Income Certificate"]
    }
  ],
  "not_eligible_schemes": [
    {
      "scheme": "PM Kisan",
      "failed_conditions": ["occupation"]
    }
  ]
}
```

---

## 🚀 How to Run Locally

### 1️⃣ Install dependencies

```bash
pip install fastapi uvicorn pandas scikit-learn googletrans==4.0.0-rc1
```

### 2️⃣ Start the API

```bash
uvicorn main:app --reload
```

### 3️⃣ Access API Docs

```
http://127.0.0.1:8000/docs
```

---

## 📊 Machine Learning Model

* Algorithm: **Logistic Regression**
* Purpose: Predict **approval probability**
* Features:

  * Income
  * Document completeness
* Output: Approval probability (%) per scheme

---

## 🌱 Social Impact

* Improves **scheme awareness**
* Reduces **rejection rates**
* Helps NGOs, CSR teams, and local governments
* Promotes **transparent & inclusive welfare delivery**

---

## 🔮 Future Enhancements

* WhatsApp / SMS alerts
* Voice-based input (IVR)
* State-wise dashboards
* Aadhaar/DigiLocker integration (mock)
* Mobile app frontend
* Insurance & pension scheme extension

---

## 👨‍💻 Author

**Avinash Verma**
Python Developer | Data Analytics | Social Impact Tech
📍 India

---

## 📜 License

MIT License – Free to use for social good.

---

### ✅ Next (Recommended)

If you want, I can now:

* Prepare **LinkedIn post + GitHub description**
* Create **architecture diagram**
* Add **insurance & pension schemes**
* Convert this into a **startup / CSR pitch deck**

Just tell me 🚀
