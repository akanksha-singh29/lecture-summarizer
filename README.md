# Lecture Summarizer

A Python CLI tool using `google-genai` (`gemini-3.5-flash-lite`) to summarize `notes.txt` into a formatted Markdown study guide (`study_guide.md`).

## Usage
```powershell
pip install -r requirements.txt
$env:GEMINI_API_KEY="your_api_key_here"
python summarizer.py
