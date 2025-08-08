from fastapi import FastAPI
from pydantic import BaseModel
import subprocess

app = FastAPI()

class AssistRequest(BaseModel):
    text: str
    mode: str
    tone: str

def call_ollama_llm(prompt: str) -> str:
    try:
        result = subprocess.run(
            ["ollama", "run", "llama3:8b"],
            input=prompt.encode('utf-8'),
            capture_output=True,
            timeout=60
        )
        return result.stdout.decode('utf-8').strip()
    except Exception as e:
        return f"Fehler beim Aufruf von Ollama: {e}"

@app.post("/assist")
def assist(req: AssistRequest):
    tone_instruction = ""
    if req.tone == "friendly":
        tone_instruction = (
            "Schreibe in einem freundlichen, einladenden Ton. Verwende eine zugängliche Sprache, "
            "die empathisch und positiv wirkt."
        )
    elif req.tone == "formal":
        tone_instruction = (
            "Formuliere in einem formellen und sachlichen Stil. Vermeide umgangssprachliche Ausdrücke "
            "und achte auf klare, respektvolle Sprache."
        )
    elif req.tone == "professional":
        tone_instruction = (
            "Verwende einen professionellen und präzisen Schreibstil. Achte auf Fachlichkeit, Klarheit "
            "und Struktur, ohne dabei unpersönlich zu wirken."
        )
    elif req.tone == "social":
        tone_instruction = (
            "Halte den Stil locker, kommunikativ und nahbar – so, als würdest du dich mit Bekannten "
            "in sozialen Medien unterhalten. Du darfst leichte Umgangssprache verwenden. "
            "Füge am Ende passende Hashtags hinzu, wie man sie auf Plattformen wie Instagram oder Twitter verwendet. "
            "Beispiel: #FreitagFeeling #Tipps #Alltag"
        )
    elif req.tone == "emojify":
        tone_instruction = (
            "Schreibe locker und unterhaltsam. Verwende Emojis, idealerweise nach fast jedem Satz, "
            "um Emotionen oder Inhalte zu unterstreichen. Achte darauf, dass sie zur Aussage passen "
            "und nicht übertrieben wirken. 😊👍🔥"
        )

    if req.mode.lower() == "grammar":
        prompt = f"""
            Korrigiere ausschließlich Rechtschreibung und Grammatik im folgenden Text.
            Ändere nichts am Stil, Ausdruck, der Wortwahl oder der Sprache.
            Gib nur den korrigierten Text zurück – ohne Kommentare, Erklärungen oder Hervorhebungen.
    
            Text:
            {req.text}
        """
    elif req.mode.lower() == "full":
        prompt = f"""
            Überarbeite den folgenden Text für einen Seminarbericht.
            Anforderungen:
            - Korrigiere Rechtschreibung und Grammatik.
            - Verbessere Stil, Ausdruck und Lesbarkeit.
            - Behalte die Bedeutung vollständig bei.
            - Bewahre die ursprüngliche Sprache des Textes; übersetze den Text nicht.
            - Nutze dieselbe Sprache wie im Original (nicht übersetzen).
            - Stimme den Ton entsprechend folgender Anweisung ab: {tone_instruction}
            - Gib nur den überarbeiteten Text aus – ohne Kommentare, Anmerkungen oder Erklärungen.
            Text:
            {req.text}
        """
    else:
        return {"assisted_text": "Unbekannter Modus."}
    response = call_ollama_llm(prompt)
    return {"assisted_text": response}
