import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from fraud_detector import detect_fraud
from planner_agent import plan_actions
from agent_executor import execute_plan
from reasoning_agent import generate_explanation

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Agentic AI", layout="wide")

# ---------------- CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

/* CARD */
.card {
    background: rgba(255,255,255,0.05);
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 15px;
}

/* CHAT */
.chat-user {
    background: #6366F1;
    color: white;
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
    width: fit-content;
}

.chat-ai {
    background: rgba(255,255,255,0.08);
    padding: 10px;
    border-radius: 10px;
    margin: 5px 0;
    width: fit-content;
}

/* STEP */
.step {
    background: rgba(255,255,255,0.05);
    padding: 8px;
    border-radius: 8px;
    margin-bottom: 6px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
col1, col2 = st.columns([6, 2])

with col1:
    st.markdown("### 🧠 Agentic AI Fraud Analyst")
    st.caption("Autonomous AI System for Fraud Detection")

with col2:
    c1, c2 = st.columns([1,1])
    with c1:
        st.button("➕ New")
    with c2:
        st.markdown("🟢 Active | 👤 SN")

# ---------------- FILE UPLOAD ----------------
# file = st.file_uploader("📂 Upload CSV Data")

# df, fraud_df = None, None

# if file:
#     df = pd.read_csv(file)
#     fraud_results = detect_fraud(df)
#     fraud_df = pd.DataFrame(fraud_results)

# ---------------- MAIN GRID ----------------
sidebar, main, right = st.columns([1.2, 3.5, 1.5])

# ================= SIDEBAR =================
with sidebar:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 🤖 Agentic AI")
    st.markdown("📊 Dashboard")
    st.markdown("💬 Chat")
    st.markdown("🕘 History")
    st.markdown("🧠 Agents")
    st.markdown("⚙️ Settings")

    st.markdown("---")
    st.success("🟢 System Active")

    st.markdown('</div>', unsafe_allow_html=True)

# ================= MAIN CONTENT =================
with main:

    # -------- CHAT CARD --------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 💬 Chat with AI")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    user_input = st.text_input("Ask something about fraud...")

    if st.button("Send") and user_input:
        st.session_state.chat.append(("user", user_input))

        with st.spinner("🤖 AI Thinking..."):
            plan = plan_actions(user_input, has_data=df is not None)
            results = execute_plan(plan, df=df)
            explanation = generate_explanation(results)

        st.session_state.chat.append(("ai", explanation))

    for role, msg in st.session_state.chat:
        if role == "user":
            st.markdown(f"<div class='chat-user'>{msg}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-ai'>{msg}</div>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # -------- KPI GRID --------
    if df is not None:
        total_txn = len(df)
        fraud_count = fraud_df["is_fraud"].sum()

        k1, k2, k3 = st.columns(3)

        k1.markdown(f'<div class="card">Transactions<br><b>{total_txn}</b></div>', unsafe_allow_html=True)
        k2.markdown(f'<div class="card">Fraud<br><b>{fraud_count}</b></div>', unsafe_allow_html=True)
        k3.markdown(f'<div class="card">Risk<br><b>{"High" if fraud_count else "Low"}</b></div>', unsafe_allow_html=True)

    # -------- CHART GRID --------
    if df is not None:
        ch1, ch2 = st.columns(2)

        with ch1:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### 📈 Transactions")

            if "amount" in df.columns:
                st.line_chart(df["amount"])

            st.markdown('</div>', unsafe_allow_html=True)

        with ch2:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### 🍩 Fraud Split")

            fig, ax = plt.subplots()
            ax.pie(
                [total_txn - fraud_count, fraud_count],
                labels=["Normal", "Fraud"],
                autopct="%1.1f%%"
            )
            st.pyplot(fig)

            st.markdown('</div>', unsafe_allow_html=True)

    # -------- TABLE --------
    if df is not None:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 📄 Transactions Data")
        st.dataframe(df)
        st.markdown('</div>', unsafe_allow_html=True)

# ================= RIGHT PANEL =================
with right:

    # -------- AGENT ACTIVITY --------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### ⚙️ Agent Activity")

    st.markdown('<div class="step">✅ Data Loaded</div>', unsafe_allow_html=True)
    st.markdown('<div class="step">✅ Fraud Detection</div>', unsafe_allow_html=True)
    st.markdown('<div class="step">🔄 Analysis Running</div>', unsafe_allow_html=True)
    st.markdown('<div class="step">⏳ Awaiting Action</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # -------- AI INSIGHT --------
    if "chat" in st.session_state:
        ai_msgs = [msg for role, msg in st.session_state.chat if role == "ai"]

        if ai_msgs:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### 🤖 AI Insight")
            st.write(ai_msgs[-1])
            st.markdown('</div>', unsafe_allow_html=True)

    # -------- ACTIONS --------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### ⚡ Actions")

    st.button("✅ Approve")
    st.button("❌ Flag Fraud")

    st.markdown('</div>', unsafe_allow_html=True)