import streamlit as st
import requests
import difflib
from typing import Dict, Any

API_URL = "http://127.0.0.1:8000"

def send_text_for_assistance(text: str, mode: str, tone: str) -> Dict[str, Any]:
    payload = {
        "text": text,
        "mode": mode,
        "tone": tone
    }
    try:
        response = requests.post(f"{API_URL}/assist", json=payload)
        return response.json()
    except requests.RequestException as e:
        st.error(f"Fehler beim Verbinden mit dem Backend: {e}")
        return {"assisted_text": ""}

def display_diff(original: str, revised: str) -> str:
    diff = difflib.ndiff(original.splitlines(), revised.splitlines())
    return "\n".join(diff)

def main():
    st.title("LLM Writing Assistant ✍️")

    st.subheader("Eingabe-Text")
    original_text = st.text_area("Gib deinen Text hier ein:", height=200)

    st.subheader("🛠️ Tools")
    tool = st.radio(
        "Wähle ein Tool:",
        ["full version", "grammar check"],
        index=0
    )

    st.subheader("🎯 Ton")
    tone = st.radio(
        "Wähle den Ton:",
        ["friendly", "formal", "professional", "social", "emojify"],
        index=0
    )

    if st.button("Let's Go 🚀"):
        if not original_text.strip():
            st.warning("Bitte gib zuerst einen Text ein.")
            return

        with st.spinner("Text wird verarbeitet..."):
            mode = "full" if tool == "full version" else "grammar"
            response = send_text_for_assistance(original_text, mode, tone)
            assisted_text = response.get("assisted_text", "")

        if assisted_text:
            st.subheader("💡 Überarbeiteter Text")
            st.text_area("Ergebnis:", value=assisted_text, height=200)

            st.subheader("🔍 Unterschiede")
            diff_text = display_diff(original_text, assisted_text)
            st.text_area("Diff Viewer:", value=diff_text, height=200)

if __name__ == "__main__":
    main()
