from pathlib import Path
from google import genai

notes_text = Path("notes.txt").read_text(encoding="utf-8")
prompt = (
    "Summarize these lecture notes into a concise study guide with "
    "bulleted key concepts and 3 quick review questions:\n\n"
    f"{notes_text}"
)

client = genai.Client()
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

summary = response.text or ""
Path("study_guide.md").write_text(summary, encoding="utf-8")
print(summary)
