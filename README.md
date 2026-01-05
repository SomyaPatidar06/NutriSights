# NutriSights | The AI-Native Ingredient Decoder

> **"Experience Food, Don't Just Read It."**

NutriSights is an AI-Native consumer health application that reimagines how we interact with ingredient labels. Instead of listing static data, NutriSights employs a **Digital Twin** that emotionally and physically reacts to products based on your specific health profile.

![NutriSights Interface](https://via.placeholder.com/800x400) <!-- Replace with actual screenshot in repo -->

## 🏆 The Problem
Traditional health apps are **Data-Heavy** and **User-Effort Intensive**. They expect you to understand what "Maltodextrin" is.
**NutriSights** is **Intent-First**. It tells you *why* it matters to *you*.

## ✨ Key Features
- **🧬 Digital Twin Engine**: A personalized avatar that reacts (bloats, crashes, smiles) to food in real-time.
- **🗣️ PlainSpeak Translation**: Converts complex chemical names into "Human Impact" statements (e.g., "High Fructose Corn Syrup" $\rightarrow$ "Fast-Acting Energy Spike").
- **⚡ No-Install Architecture**: Built with a hybrid Python/Static stack for zero-friction performance.

## 🚀 How to Run

### Prerequisites
- Python 3.8+

### Steps
1. **Clone & Enter**
   ```bash
   git clone https://github.com/yourusername/nutrisights.git
   cd nutrisights
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ignite**
   ```bash
   python -m uvicorn main:app --reload
   ```
   Open `http://localhost:8000` (or the port shown in terminal).

## 🛠️ Tech Stack
- **Backend**: Python (FastAPI) - For rapid reasoning login.
- **Frontend**: Vanilla JS + Vue 3 (CDN) - For reactive state management without build steps.
- **Styling**: TailwindCSS (CDN) + Custom Glassmorphism.
- **Icons**: Phosphor Icons.

## 🧠 Design Philosophy
We followed the "AI-Native" principle:
*   **No Filters**: The app adapts to you; you don't toggle filters for every search.
*   **Reasoning over Retrieval**: It doesn't just look up data; it infers impact based on context (e.g., "Safe for most, but bad for *your* sugar sensitivity").

---
*Built for the Code to Innovate Hackathon 2026.*
