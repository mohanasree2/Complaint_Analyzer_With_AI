# 📋 Complaint Analyzer — Generative AI Project

A Generative AI system that reads customer complaint text, classifies the complaint category,
estimates severity, and recommends an appropriate action.

---

##  Project Structure

```
complaint_analyzer/
│
├── prompt.py          ← Prompt Template (tells AI what to do)
├── model.py           ← Connects to Google Gemini AI
├── parser.py          ← Validates & structures the AI output
├── main.py            ← Entry point for CLI testing
├── app.py             ← Streamlit Web UI
│
├── requirements.txt   ← Python packages needed
├── .env               ← YOUR actual API key (create this yourself)

```

---

##  How the System Works (Flow)

```
User types complaint
        ↓
  prompt.py — formats the complaint into a structured prompt
        ↓
  model.py  — sends prompt to Google Gemini AI
        ↓
  parser.py — extracts and validates JSON from AI response
        ↓
  Result displayed (category, severity, root_issue, action)
```

---

##  Setup Instructions (Step by Step)

### Step 1 — Get a Free Gemini API Key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the key — you'll need it in the next step

### Step 2 — Create Your `.env` File
In the project folder, create a file named `.env` (no extension) with this content:

```
GEMINI_API_KEY=paste_your_key_here
```

### Step 3 — Install Dependencies
Open your terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

### Step 4 — Run the App

**Option A: Web UI (Recommended)**
```bash
streamlit run app.py
```
**Option B: Command Line**
```bash
python main.py
```
This runs 5 test complaints and prints results to the terminal.

---

##  Output Schema

The AI always returns data in this exact structure:

```json
{
  "complaint_category": "Delivery Service",
  "severity": "High",
  "root_issue": "Significant delivery delay and poor food condition on arrival.",
  "recommended_action": "Apologize to the customer, investigate delivery timing, and offer compensation or refund."
}
```

| Field                | Type   | Description                                |
|----------------------|--------|--------------------------------------------|
| `complaint_category` | string | Type of complaint (e.g. Billing, Delivery) |
| `severity`           | string | High / Medium / Low                        |
| `root_issue`         | string | Core problem found in the complaint        |
| `recommended_action` | string | Suggested next step for the business       |

---

##  Test Cases

| Complaint Type              | Expected Severity |
|-----------------------------|-------------------|
| Late delivery + cold food   | High              |
| Duplicate charge            | High              |
| Damaged packaging           | Medium            |
| App loading slowly          | Low               |
| Vague / unclear complaint   | Low or Medium     |

---

##  Deployment (Streamlit Cloud or HuggingFace)

1. Push this project to a GitHub repository
2. Go to https://streamlit.io/cloud and sign in or go to https://huggingface.co/ for Hugging Face
3. Click **New App** → select your repo → set main file as `app.py`  or **New Space** for Hugging Face
4. Under **Advanced Settings → Secrets**, add:
   ```
   GEMINI_API_KEY = "your_key_here"
   ```

   - for hugging face,update the **README.md** file with the appropriate version(SDK) and  streanlit
   - commit changes by uploading the filesin it,make sure that the model shows **running** after uploading files then model runs or make some chnages accordingly based on the versions
5. Click **Deploy** — your app will be live in minutes!  or Click on **APP** to see the interface of the project 

---

##  Technologies Used

| Technology              | Purpose                                  |
|-------------------------|------------------------------------------|
| Google Gemini 2.5 Flash | AI model for natural language analysis   |
| Pydantic v2             | Output schema validation                 |
| python-dotenv           | Secure API key management                |
| Streamlit               | Web UI framework                         |
| Python 3.9+             | Programming language                     |


Hugging Face link of project deployment : https://huggingface.co/spaces/Mohanasree-2/Complaint_Analyzer_With_AI
