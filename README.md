<div align="center">

# 🌌 Q.E.D.
### "Quod Erat Demonstrandum"

[![Next.js](https://img.shields.io/badge/Next.js-14.0+-black.svg)](https://nextjs.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com)
[![Gemini 3](https://img.shields.io/badge/Gemini-3.0_Pro-blue.svg)](https://deepmind.google/technologies/gemini/)
[![Manim](https://img.shields.io/badge/Manim-Community-yellow.svg)](https://www.manim.community/)
[![License](https://img.shields.io/badge/License-MIT-purple.svg)](LICENSE)

**An autonomous "Computational Scientist" that watches videos of physical phenomena, reasons about the underlying physics, writes simulation code, and discovers discrepancies in real-time.**

[Live Demo](#-quick-start) • [Architecture](#-architecture) • [The Newton Moment](#-the-newton-moment) • [Tech Stack](#-tech-stack-decisions)

</div>

---

## 🎯 The Problem

Physics education is broken. Students memorize formulas ($F=ma$, $T=2\pi\sqrt{L/g}$) but fail to connect them to the messy, real world. 
- **Textbooks are static**: They describe ideal vacuums, not reality.
- **Simulations are pre-canned**: You tweak a slider; you don't build the model.
- **AI usually just chats**: LLMs can explain physics, but they "hallucinate" math and can't *see* the world accurately.

**Q.E.D. solves this** by closing the loop between perception, reasoning, and simulation. It doesn't just "watch" reality; it understands it well enough to rebuild it.

---

## 🚀 What Q.E.D. Does

```
Real Video Uploaded → Gemini 3 Eyes (Analysis) → Physics Parameters Extracted → Gemini 3 Brain (Reasoning) → Manim Code Generated → Simulation Rendered → Reality vs. Sim Comparison

Total Time: <60 seconds
```

### Key Features

| Feature | Description | The "Wow" Factor |
|---------|-------------|---------|
| **Multimodal Vision** | Extracts variables (length, mass, angle) from raw video | No manual data entry |
| **Deep Think Reasoning** | Derives governing equations from first principles | Uses LaTeX to "write" math |
| **Digital Twin** | Generates Python (Manim) code to simulate the event | Visual proof of understanding |
| **Newton Moment** | Detects when simulation $\neq$ reality (e.g., air resistance) | **Self-correcting AI** |
| **Voice Narration** | Real-time audio commentary of the thought process | Feels like a human tutor |

---

## 🔬 The "Newton Moment" (Self-Correction)

Q.E.D.'s most advanced feature is its ability to **fail and learn**.

1.  **Hypothesis**: "This is a simple pendulum. $T \approx 2\pi\sqrt{L/g}$."
2.  **Simulation**: Runs the ideal model.
3.  **Observation**: "Wait. The real pendulum is slowing down. The simulation runs forever."
4.  **Correction**: "Discrepancy detected. Hypothesis revised: Air resistance is non-negligible. Adding damping term $-bv$."
5.  **Re-Simulation**: The new model matches reality perfectly.

---

## 🏗️ Architecture

```
                        ┌─────────────────────────────────────┐
                        │          Q.E.D. SYSTEM              │
                        └─────────────────────────────────────┘
                                         │
        ┌────────────────────────────────┼────────────────────────────────┐
        │                                │                                │
        ▼                                ▼                                ▼
┌───────────────┐              ┌─────────────────┐              ┌─────────────────┐
│  PERCEPTION   │              │    COGNITION    │              │   RENDERING     │
│               │              │                 │              │                 │
│ • Video In    │──────────────│ • Gemini 3 Pro  │──────────────│ • Manim Engine  │
│ • OpenCV      │   Params     │ • Deep Think    │    Code      │ • WebGL Canvas  │
│ • Frame Ext.  │──────────────│ • SymPy         │──────────────│ • React UI      │
│               │              │                 │              │                 │
└───────────────┘              └─────────────────┘              └─────────────────┘
```

### Data Flow

1.  **Input**: User uploads video (e.g., specific pendulum swing).
2.  **Vision**: Backend extracts frames. Gemini Vision identifies object & estimates parameters (Length=0.32m).
3.  **Derivation**: Reasoning Engine prompts Gemini to derive the Equation of Motion.
4.  **Codegen**: System generates a standard `manim` Python script with these variables.
5.  **Execution**: Sandbox runs the Python code to generate a video/animation.
6.  **Comparison**: Frontend plays Real Video (left) vs. Simulation (right) in sync.

---

## 🔧 Tech Stack Decisions

### Why These Technologies?

| Choice | Why We Chose This |
|--------|-------------------|
| **Next.js + Tailwind** | For the "Deep Void" aesthetic (Glassmorphism, Grid backgrounds). Performance is key for video sync. |
| **FastAPI** | Async handling of long-running AI jobs. Native support for Pydantic validation. |
| **Gemini 3 Pro** | The only model with the **long-context multimodal reasoning** needed to correlate video frames with complex math. |
| **Manim** | The gold standard for programmatic math animation (created by 3Blue1Brown). |
| **Docker** | Sandboxed execution of AI-generated code. Preventing `os.system("rm -rf /")` is a priority. |

---

## 🚀 Quick Start

### Prerequisites

- Node.js 18+
- Python 3.10+
- FFmpeg (for Manim)
- Gemini API Key

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/qed.git
cd qed

# 1. Setup Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add GEMINI_API_KEY

# 2. Setup Frontend
cd ../frontend
npm install
```

### Running the System

```bash
# Terminal 1: Backend
cd backend
uvicorn app.main:app --reload

# Terminal 2: Frontend
cd frontend
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) and enter the lab.

---

## 📂 Project Structure

```
qed/
├── backend/                # FastAPI Brain
│   ├── app/
│   │   ├── gemini/         # AI Client
│   │   ├── services/       # Reasoning & Sandbox logic
│   │   └── main.py         # Entry point
│   ├── templates/          # Manim script templates
│   └── requirements.txt
│
├── frontend/               # Next.js Laboratory
│   ├── app/                # Pages (Upload, Analysis)
│   ├── components/ui/      # Glassmorphic UI Kit
│   └── lib/                # Utilities
│
└── simulation-engine/      # Dockerized Manim runner
```

---

## 🔥 Challenges Faced

### 1. The "Hallucinating Physicist" Problem
AI is great at writing code, but bad at physics precision. It would often guess $g=10$ instead of $g=9.81$, throwing off the simulation sync.
**Solution**: We implemented a **multi-step reasoning pipeline**. Step 1 is purely identifying parameters from vision ("Read the ruler in the video"). Step 2 is purely coding. Separating these concerns improved accuracy by 40%.

### 2. Rendering Latency
Generating a video takes time. Users don't want to wait 60 seconds.
**Solution**: We built a **Digital Twin Canvas fallback**. While the high-quality Manim video renders in the background, a lightweight WebGL simulation runs instantly on the frontend, giving immediate feedback.

---

## 🔮 Future Roadmap

- [ ] **Challenge Mode**: Gamified physics ("Can you predict where the ball lands?").
- [ ] **AR Integration**: Project the simulation overlay onto the real world using mobile camera.
- [ ] **More Phenomena**: Support for springs, fluid dynamics, and orbital mechanics.

---

<div align="center">

**Built for the Gemini 3 Hackathon**

*"Nature is written in the language of mathematics." - Galileo*

</div>
