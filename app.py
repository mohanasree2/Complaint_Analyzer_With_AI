# app.py
# This is the Streamlit Web UI for the Complaint Analyzer.
# Run it with: streamlit run app.py

import streamlit as st
import json
from prompt import build_prompt
from model import call_model
from parser import parse_response

# ── Page Configuration ────────────────────────────────────────────────────
st.set_page_config(
    page_title="Complaint Analyzer",
    page_icon="📋 ",
    layout="centered"
)

# ── Custom Styling ────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #f8f9fa; }
    .stTextArea textarea { font-size: 15px; }
    .result-box {
        background: #ffffff;
        border-left: 5px solid #4CAF50;
        padding: 15px 20px;
        border-radius: 8px;
        margin: 10px 0;
        box-shadow: 0 1px 4px rgba(0,0,0,0.08);
    }
    .severity-high   { color: #d32f2f; font-weight: bold; }
    .severity-medium { color: #f57c00; font-weight: bold; }
    .severity-low    { color: #388e3c; font-weight: bold; }
</style>
""", unsafe_allow_html=True)


# ── Header ────────────────────────────────────────────────────────────────
st.title("📋 Complaint Analyzer")
st.markdown("**AI-powered tool to classify, assess severity, and recommend actions for customer complaints.**")
st.divider()


# ── Example Complaints Dropdown ───────────────────────────────────────────
examples = {
    "Select an example...": "",
    "🍕 Late food delivery": "My food order arrived two hours late and it was completely cold when delivered.",
    "💳 Duplicate charge": "I was charged twice for the same order and my account shows a duplicate transaction of $49.99.",
    "📦 Damaged packaging": "The packaging of my product was damaged but the item inside seems fine.",
    "📱 Slow app": "The app took a little longer than usual to load today.",
    "❓ Vague complaint": "I'm not happy with my experience. Things didn't go well.",
}

selected = st.selectbox("Try an example complaint:", list(examples.keys()))
default_text = examples[selected]

# ── Input Text Area ───────────────────────────────────────────────────────
complaint_input = st.text_area(
    "✍️ Enter the customer complaint below:",
    value=default_text,
    height=140,
    placeholder="e.g. My order arrived two hours late and the food was cold..."
)

# ── Analyze Button ────────────────────────────────────────────────────────
analyze_btn = st.button("🔍 Analyze Complaint", type="primary", use_container_width=True)

if analyze_btn:
    if not complaint_input.strip():
        st.warning("⚠️ Please enter a complaint before analyzing.")
    else:
        with st.spinner("Analyzing complaint with AI..."):
            try:
                # Run the full pipeline
                prompt = build_prompt(complaint_input)
                raw_response = call_model(prompt)
                result = parse_response(raw_response)

                # ── Display Results ───────────────────────────────────────
                st.success("✅ Analysis complete!")
                st.divider()

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("**📁 Complaint Category**")
                    st.info(result.complaint_category)

                with col2:
                    severity_color = {
                        "High": "🔴", "Medium": "🟡", "Low": "🟢"
                    }.get(result.severity, "⚪")
                    st.markdown("**🚨 Severity Level**")
                    st.info(f"{severity_color} {result.severity}")

                st.markdown("**🔎 Root Issue**")
                st.markdown(
                    f'<div class="result-box">{result.root_issue}</div>',
                    unsafe_allow_html=True
                )

                st.markdown("**✅ Recommended Action**")
                st.markdown(
                    f'<div class="result-box">{result.recommended_action}</div>',
                    unsafe_allow_html=True
                )

                # ── Raw JSON Output ───────────────────────────────────────
                with st.expander("🧾 View Raw JSON Output"):
                    st.json(result.model_dump())

            except ValueError as ve:
                st.error(f"❌ Parsing Error: {ve}")
            except Exception as e:
                err_msg = str(e)
                if "GEMINI_API_KEY" in err_msg:
                    st.error("🔑 API Key Missing! Add `GEMINI_API_KEY=your_key` to your `.env` file.")
                else:
                    st.error(f"❌ Unexpected Error: {e}")

# ── Footer ────────────────────────────────────────────────────────────────
st.divider()
st.markdown(
    "<p style='text-align:center; color:gray; font-size:13px;'>"
    "Built with Google Gemini · Pydantic · Streamlit</p>",
    unsafe_allow_html=True
)
