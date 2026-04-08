

---

🚀 How to Run

1. Install dependencies

pip install -r requirements.txt

2. Set API key

export HF_TOKEN=your_api_key_here

3. Run project

python inference.py

---
🧠 Customer Support Triage Environment

This project simulates an AI system that classifies customer queries into:

- Category (Billing, Technical, General)
- Priority (High, Medium, Low)
⚙️ Environment Details

- Observation: Customer message
- Action: Category + Priority + Response
- Reward: Based on correct classification

---

🧩 Tasks

- Easy → Classification
- Medium → Priority Detection
- Hard → Full Triage

---

🐳 Docker

Build:
docker build -t openenv-project .

Run:
docker run openenv-project

---

📁 Structure

openenv-project/

├── env/
├── inference.py
├── openenv.yaml
├── requirements.txt
├── Dockerfile
├── README.md

---

✅ Features

- Real-world simulation
- OpenEnv compliant
- 3 tasks (easy → hard)
- Reward-based evaluation

