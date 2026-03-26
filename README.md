# 🧠 VeriScope AI

**VeriScope AI** is a multi-agent AI system that analyzes real-world claims, gathers evidence from the internet, and determines whether the claim is **true, false, or uncertain** — with a clear explanation.

---

## 🚀 Features

* 🔍 **Claim Analysis**
  Extracts entities, intent, and structure from user input.

* 🌐 **Live Web Research**
  Uses Tavily API to fetch relevant, real-time information.

* 🧠 **Evidence Processing**
  Converts raw search results into structured arguments (support vs contradict).

* ⚖️ **Logical Reasoning Engine**
  Computes confidence scores using deterministic logic (not just AI guesses).

* 🧾 **Human-Friendly Verdicts**
  Generates clear explanations while preserving logical correctness.

---

## 🧩 System Architecture

```
User Input
   ↓
Claim Analyzer 🧠
   ↓
Research Agent 🌐 (Tavily)
   ↓
Evidence Processor 🧠
   ↓
Reasoning Agent ⚖️
   ↓
Verdict Agent 🧾
   ↓
Final Output
```

---

## 🛠️ Tech Stack

* **Python**
* **Groq (LLaMA 3)** – LLM for structured extraction & explanation
* **Tavily API** – Real-time web search
* **Pydantic** – Data validation and schema design
* **Regex + Custom Logic** – Robust parsing and reasoning

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/veriscope-ai.git
cd veriscope-ai
```

### 2. Create virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## ▶️ Usage

Run the system:

```bash
python -m scripts.test_reasoning
```

Enter a claim:

```text
Python is faster than C
```

### Example Output:

```
Verdict: FALSE
Confidence: 23%

Explanation:
Most evidence suggests that C is significantly faster than Python due to its compiled nature, while Python is interpreted. Although exceptions exist, the claim is generally incorrect.
```

---

## 🧠 Key Design Principles

* **LLM ≠ Source of Truth**
  Logical reasoning is handled deterministically.

* **Separation of Concerns**
  Each agent has a single responsibility.

* **Robustness over Perfection**
  Handles noisy, incomplete, and inconsistent LLM outputs.

* **Extensibility**
  Modular design allows easy upgrades (better models, search APIs, UI).

---

## 📌 Future Improvements

* 🌐 Web UI (Streamlit / Flask)
* 📊 Source credibility scoring
* ⚡ Caching for faster responses
* 🧠 Better semantic deduplication
* 💬 Conversational interface

---

## 👨‍💻 Author

**Soumitra Rajguru**

---

## ⭐ Why this project matters

This project demonstrates:

* Multi-agent system design
* Real-world data integration
* AI + deterministic logic hybrid systems
* Handling LLM limitations in production scenarios

---

## 📜 License

This project is open-source and available under the MIT License.