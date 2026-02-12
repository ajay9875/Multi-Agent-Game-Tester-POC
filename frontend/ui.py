import streamlit as st
import requests

st.set_page_config(page_title="AI Game Tester", layout="wide")
st.title("🎮 AI Multi-Agent Game Tester")

url = st.text_input("Game URL", "https://play.ezygamers.com/")

if st.button("Start AI Testing"):
    with st.spinner("Initializing Agents..."):
        res = requests.post("http://localhost:8000/run-test", json={"url": url})
        if res.status_code == 200:
            st.success("Testing Started! Check back in a few minutes.")
        else:
            st.error("Failed to start testing.")

if st.button("Refresh Report"):
    try:
        report = requests.get("http://localhost:8000/report").json()
        st.json(report)
    except Exception as e:
        st.error(f"Could not fetch report: {e}")