# ⚔️ Knight's Quest — Q-Learning Agent

A reinforcement learning agent — a brave knight — that learns to navigate
a 6×6 cursed maze and rescue the Queen from the dark tower, while avoiding deadly traps.

Built with **Q-Learning** and deployed as a **Streamlit web app**.

## 🚀 Live Demo
> _Paste your Streamlit link here after deployment_

## 🧠 How it works
- The knight explores the maze using an **ε-greedy policy**
- Every move updates a **Q-table** using the Bellman equation
- Over time the knight learns the optimal path to rescue the Queen

## ⚙️ Parameters
| Parameter | Value |
|---|---|
| Grid Size | 6 × 6 |
| Alpha (learning rate) | 0.1 |
| Gamma (discount) | 0.9 |
| Epsilon (exploration) | 0.2 |
| Traps | 4 |

## 📦 Run locally
```bash
pip install streamlit numpy
streamlit run app.py
```
