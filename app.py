import streamlit as st
import random
import numpy as np
import pickle
import os
import time

# ─────────────────────────────────────────
# Page config  (must be first Streamlit call)
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Knight's Quest · Q-Learning",
    page_icon="⚔️",
    layout="centered",
)

# ─────────────────────────────────────────
# CSS — Medieval gold & stone theme
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=MedievalSharp&family=Cinzel:wght@400;700&family=IM+Fell+English:ital@0;1&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background-color: #1A1510 !important;
    font-family: 'IM Fell English', serif;
}
[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer, header { visibility: hidden; }

/* ── Title block ─────────────────────────── */
.title-block {
    text-align: center;
    padding: 18px 0 6px 0;
    border-bottom: 2px solid #7A5C1E;
    margin-bottom: 14px;
    position: relative;
}
.title-main {
    font-family: 'Cinzel', serif;
    font-size: 1.9rem;
    font-weight: 700;
    color: #E8C96A;
    letter-spacing: 0.18em;
    text-shadow: 0 0 18px #C9A84C88;
}
.title-sub {
    font-family: 'IM Fell English', serif;
    font-size: 0.85rem;
    color: #8A7250;
    font-style: italic;
    margin-top: 2px;
}
.title-ornament {
    color: #7A5C1E;
    font-size: 1.1rem;
    letter-spacing: 0.3em;
}

/* ── Stat cards ──────────────────────────── */
.stat-row {
    display: flex;
    gap: 8px;
    margin-bottom: 12px;
}
.stat-card {
    flex: 1;
    background: #221A10;
    border: 1px solid #5A4020;
    border-radius: 8px;
    padding: 10px 6px 8px 6px;
    text-align: center;
    position: relative;
}
.stat-bar {
    height: 3px;
    border-radius: 2px;
    margin: 0 auto 7px auto;
    width: 75%;
}
.stat-value {
    font-family: 'Cinzel', serif;
    font-size: 1.4rem;
    font-weight: 700;
    line-height: 1.1;
}
.stat-label {
    font-family: 'Cinzel', serif;
    font-size: 0.55rem;
    color: #8A7250;
    letter-spacing: 0.1em;
    margin-top: 4px;
}

/* ── Grid ────────────────────────────────── */
.grid-wrap {
    background: #1A1510;
    border: 2px solid #C9A84C;
    border-radius: 10px;
    padding: 10px;
    margin-bottom: 12px;
    box-shadow: 0 0 24px #C9A84C22;
}
table.maze {
    border-collapse: collapse;
    margin: 0 auto;
    table-layout: fixed;
}
table.maze td {
    width: 78px;
    height: 78px;
    text-align: center;
    vertical-align: middle;
    font-size: 1.85rem;
    border: 1px solid #4A3820;
    background-image: repeating-linear-gradient(
        0deg, transparent, transparent 13px, #14100C 13px, #14100C 14px
    ), repeating-linear-gradient(
        90deg, transparent, transparent 27px, #14100C 27px, #14100C 28px
    );
}
.cell-even { background-color: #3B2F22; }
.cell-odd  { background-color: #231C14; }
.cell-trap { background-color: #2D0A0A !important; border: 2px solid #8B1A1A !important; }
.cell-goal { background-color: #0D1F0D !important; border: 2px solid #2E7D32 !important; }
.cell-knight      { background-color: #1A1400 !important; border: 2px solid #C9A84C !important;
                     box-shadow: inset 0 0 12px #C9A84C44; }

/* ── Reward bar ──────────────────────────── */
.reward-bar {
    text-align: center;
    font-family: 'IM Fell English', serif;
    font-style: italic;
    font-size: 0.9rem;
    padding: 7px;
    border-radius: 6px;
    margin-bottom: 10px;
    background: #2A221A;
    border: 1px solid #5A4020;
}

/* ── Status banners ──────────────────────── */
.banner-rescued {
    background: #0A150A;
    border: 2px solid #C9A84C;
    border-radius: 10px;
    text-align: center;
    padding: 14px;
    font-family: 'Cinzel', serif;
    color: #E8C96A;
    font-size: 1.2rem;
    font-weight: 700;
    margin-bottom: 10px;
    text-shadow: 0 0 10px #C9A84C88;
    letter-spacing: 0.08em;
}
.banner-trap {
    background: #2A0A0A;
    border: 2px solid #C0392B;
    border-radius: 10px;
    text-align: center;
    padding: 14px;
    font-family: 'Cinzel', serif;
    color: #E74C3C;
    font-size: 1.1rem;
    font-weight: 700;
    margin-bottom: 10px;
    letter-spacing: 0.06em;
}

/* ── Start screen ────────────────────────── */
.start-card {
    background: #221A10;
    border: 2px solid #C9A84C;
    border-radius: 16px;
    padding: 36px 32px 30px 32px;
    text-align: center;
    max-width: 430px;
    margin: 30px auto 0 auto;
    box-shadow: 0 0 40px #C9A84C22;
    position: relative;
}
.start-card::before {
    content: "· · · · · · · · · · · · · · · · · · · ·";
    display: block;
    color: #5A4020;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    margin-bottom: 14px;
}
.start-title {
    font-family: 'Cinzel', serif;
    font-size: 2rem;
    font-weight: 700;
    color: #E8C96A;
    letter-spacing: 0.15em;
    text-shadow: 0 0 18px #C9A84C88;
    margin-bottom: 4px;
}
.start-sub {
    font-family: 'IM Fell English', serif;
    color: #8A7250;
    font-size: 0.9rem;
    font-style: italic;
    margin-bottom: 18px;
}
.start-lore {
    font-family: 'IM Fell English', serif;
    color: #8A7250;
    font-size: 0.82rem;
    font-style: italic;
    line-height: 1.6;
    margin: 10px 0 16px 0;
}
.start-divider {
    border: none;
    border-top: 1px solid #5A4020;
    margin: 14px 0;
}
.info-row {
    display: flex;
    justify-content: space-between;
    font-family: 'IM Fell English', serif;
    font-size: 0.85rem;
    padding: 5px 0;
    border-bottom: 1px dotted #3A2810;
}

/* ── Streamlit button override ───────────── */
div.stButton > button {
    background-color: #C9A84C !important;
    color: #1A1510 !important;
    font-family: 'Cinzel', serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.08em !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 10px 28px !important;
    width: 100%;
    transition: background 0.2s;
}
div.stButton > button:hover {
    background-color: #E8C96A !important;
    color: #0A0A05 !important;
}

/* Slider label */
[data-testid="stSlider"] label {
    color: #8A7250 !important;
    font-family: 'IM Fell English', serif !important;
    font-style: italic !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# Q-Learning constants  (UNCHANGED)
# ─────────────────────────────────────────
GRID_SIZE = 6
TRAPS     = [(1,3),(2,2),(3,4),(4,1)]
GOAL      = (5,5)

alpha   = 0.1
gamma   = 0.9
epsilon = 0.2
actions = [0,1,2,3]

QTABLE_FILE = "maze_qtable.pkl"

# ─────────────────────────────────────────
# Q-Learning functions  (UNCHANGED)
# ─────────────────────────────────────────
def load_qtable():
    if os.path.exists(QTABLE_FILE):
        with open(QTABLE_FILE, "rb") as f:
            return pickle.load(f)
    return {}

def save_qtable(q_table):
    with open(QTABLE_FILE, "wb") as f:
        pickle.dump(q_table, f)

def choose_action(state, q_table):
    if random.uniform(0,1) < epsilon:
        return random.choice(actions)
    return int(np.argmax(q_table.get(state, [0,0,0,0])))

def update_q(q_table, state, action, reward, next_state):
    if state not in q_table:
        q_table[state] = [0,0,0,0]
    if next_state not in q_table:
        q_table[next_state] = [0,0,0,0]
    predict = q_table[state][action]
    target  = reward + gamma * max(q_table[next_state])
    q_table[state][action] += alpha * (target - predict)
    return q_table

def move_agent(pos, action):
    r, c = pos
    new_r, new_c = r, c
    if action == 0 and r > 0:               new_r -= 1
    elif action == 1 and r < GRID_SIZE - 1: new_r += 1
    elif action == 2 and c > 0:             new_c -= 1
    elif action == 3 and c < GRID_SIZE - 1: new_c += 1
    return (new_r, new_c), (new_r, new_c) != (r, c)

# ─────────────────────────────────────────
# Session state init
# ─────────────────────────────────────────
def init_state():
    defaults = {
        "started":       False,
        "agent_pos":     (0, 0),
        "runs":          1,
        "success_count": 0,
        "best_steps":    999,
        "current_steps": 0,
        "last_reward":   0,
        "q_table":       load_qtable(),
        "status":        "running",
        "auto_run":      True,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─────────────────────────────────────────
# Grid renderer  — medieval style
# ─────────────────────────────────────────
def render_grid():
    ap = st.session_state.agent_pos

    rows = []
    for r in range(GRID_SIZE):
        cells = []
        for c in range(GRID_SIZE):
            pos = (r, c)
            is_knight = (pos == ap)

            if is_knight:
                css   = "cell-knight"
                emoji = "♞"   # chess knight — fits perfectly
            elif pos in TRAPS:
                css   = "cell-trap"
                emoji = "⚔️"
            elif pos == GOAL:
                css   = "cell-goal"
                emoji = "♛"
            else:
                css   = "cell-even" if (r+c)%2==0 else "cell-odd"
                # subtle coord label on last row
                if r == GRID_SIZE - 1:
                    emoji = f'<span style="font-size:0.5rem;color:#5A4020">{c}</span>'
                else:
                    emoji = ""

            cells.append(f'<td class="{css}">{emoji}</td>')
        rows.append("<tr>" + "".join(cells) + "</tr>")

    html = (
        '<div class="grid-wrap">'
        '<table class="maze">'
        + "".join(rows) +
        "</table></div>"
    )
    st.markdown(html, unsafe_allow_html=True)

# ─────────────────────────────────────────
# Stat cards
# ─────────────────────────────────────────
def render_stats():
    best = "-" if st.session_state.best_steps == 999 else str(st.session_state.best_steps)
    cards = [
        ("#C9A84C", "QUEST",   str(st.session_state.runs)),
        ("#27AE60", "RESCUES", str(st.session_state.success_count)),
        ("#E8C96A", "BEST",    best),
        ("#E8D5A3", "STEPS",   str(st.session_state.current_steps)),
    ]
    html = '<div class="stat-row">'
    for color, label, value in cards:
        html += f"""
        <div class="stat-card">
            <div class="stat-bar" style="background:{color}"></div>
            <div class="stat-value" style="color:{color}">{value}</div>
            <div class="stat-label">{label}</div>
        </div>"""
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

# ─────────────────────────────────────────
# Reward bar
# ─────────────────────────────────────────
def render_reward():
    rw = st.session_state.last_reward
    if rw > 0:
        color, icon = "#27AE60", "✦"
    elif rw < -10:
        color, icon = "#C0392B", "✖"
    else:
        color, icon = "#8A7250", "·"
    st.markdown(
        f'<div class="reward-bar" style="color:{color}">'
        f'{icon} &nbsp; Last Reward: &nbsp; <b>{rw:+}</b> &nbsp; {icon}</div>',
        unsafe_allow_html=True
    )

# ─────────────────────────────────────────
# One Q-learning step  (UNCHANGED logic)
# ─────────────────────────────────────────
def step():
    s  = st.session_state
    qt = s.q_table

    state  = s.agent_pos
    action = choose_action(state, qt)

    new_pos, actually_moved = move_agent(s.agent_pos, action)
    s.agent_pos  = new_pos
    next_state   = s.agent_pos
    reward       = -1

    if actually_moved:
        s.current_steps += 1

    # Trap hit
    if s.agent_pos in TRAPS:
        reward         = -100
        s.last_reward  = reward
        s.q_table      = update_q(qt, state, action, reward, next_state)
        save_qtable(s.q_table)
        s.runs        += 1
        s.status       = "trap"
        s.agent_pos    = (0, 0)
        s.current_steps = 0
        return

    # Goal reached
    if s.agent_pos == GOAL:
        reward = 100

    s.q_table     = update_q(qt, state, action, reward, next_state)
    s.last_reward = reward

    if reward == 100:
        s.success_count += 1
        if s.current_steps < s.best_steps:
            s.best_steps = s.current_steps
        save_qtable(s.q_table)
        s.runs         += 1
        s.status        = "rescued"
        s.agent_pos     = (0, 0)
        s.current_steps = 0
    else:
        s.status = "running"

# ─────────────────────────────────────────
# START SCREEN
# ─────────────────────────────────────────
if not st.session_state.started:

    st.markdown("""
    <div class="title-block">
        <div class="title-ornament">· ⚔ · ⚔ · ⚔ ·</div>
        <div class="title-main">KNIGHT'S QUEST</div>
        <div class="title-sub">~ A Q-Learning Adventure ~</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="start-card">
        <div class="start-title">⚔ KNIGHT'S QUEST ⚔</div>
        <div class="start-sub">~ A Q-Learning Adventure ~</div>
        <div class="start-lore">
            A brave knight navigates the cursed maze<br>
            to rescue the Queen from the dark tower.<br>
            <i>Only wisdom shall light the path.</i>
        </div>
        <hr class="start-divider">
        <div class="info-row">
            <span style="color:#8A7250">Maze</span>
            <span style="color:#E8D5A3">{GRID_SIZE} × {GRID_SIZE}</span>
        </div>
        <div class="info-row">
            <span style="color:#8A7250">Traps</span>
            <span style="color:#C0392B">{len(TRAPS)}</span>
        </div>
        <div class="info-row">
            <span style="color:#8A7250">Objective</span>
            <span style="color:#27AE60">Rescue the Queen  ♛</span>
        </div>
        <hr class="start-divider">
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("⚔   BEGIN QUEST"):
            st.session_state.started = True
            st.rerun()

    st.stop()

# ─────────────────────────────────────────
# MAIN GAME SCREEN
# ─────────────────────────────────────────
st.markdown("""
<div class="title-block">
    <div class="title-ornament">· ⚔ · ⚔ · ⚔ ·</div>
    <div class="title-main">KNIGHT'S QUEST</div>
    <div class="title-sub">~ Q-Learning Agent ~</div>
</div>
""", unsafe_allow_html=True)

render_stats()

# Status banners
if st.session_state.status == "rescued":
    st.markdown(
        f'<div class="banner-rescued">'
        f'♛ &nbsp; QUEEN RESCUED! &nbsp; ♛'
        f'<br><span style="font-size:0.8rem;font-weight:400;color:#C9A84C">'
        f'Total Rescues: {st.session_state.success_count}</span></div>',
        unsafe_allow_html=True
    )
elif st.session_state.status == "trap":
    st.markdown(
        '<div class="banner-trap">'
        '⚔️ &nbsp; THE KNIGHT FELL INTO A TRAP! &nbsp; Retreating...'
        '</div>',
        unsafe_allow_html=True
    )

render_grid()
render_reward()

# ─────────────────────────────────────────
# Speed slider
# ─────────────────────────────────────────
speed = st.slider(
    "🕯️ Speed",
    min_value=1, max_value=10, value=4,
    help="1 = slow & steady  |  10 = swift as an arrow"
)
delay = round(1.2 - (speed - 1) * (1.15 / 9), 3)

# ─────────────────────────────────────────
# Controls
# ─────────────────────────────────────────
col1, col2, col3 = st.columns(3)
with col1:
    step_btn = st.button("⏭ Step Once")
with col2:
    auto_label = "⏸ Pause" if st.session_state.auto_run else "▶ Resume"
    if st.button(auto_label):
        st.session_state.auto_run = not st.session_state.auto_run
        st.rerun()
with col3:
    if st.button("🔄 Reset All"):
        for key in ["agent_pos","runs","success_count","best_steps",
                    "current_steps","last_reward","status","auto_run"]:
            del st.session_state[key]
        st.rerun()

# Manual step
if step_btn:
    step()
    st.rerun()

# Auto-run — 1 step per rerun, speed from slider
if st.session_state.auto_run:
    step()
    time.sleep(delay)
    st.rerun()
