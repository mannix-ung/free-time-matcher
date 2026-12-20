# Free Time Matcher

Paste your group's uni timetables and see when everyone's free. An LLM pulls out each person's busy times, you check them, and a weekly grid shows the shared free slots. Built with Python + Streamlit for Cosmo Hacks 2026 (College division).

## Run it locally
```
git clone https://github.com/mannix-ung/free-time-matcher.git
cd free-time-matcher
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```
Windows on ARM: Streamlit needs pyarrow, which has no ARM wheels. Make the venv with x64 Python instead (`py -V:3.12-64 -m venv .venv`).

Run tests with `pytest`.

## How it works
1. Each person pastes their timetable text.
2. `matcher/parser.py` sends it to an LLM and gets back busy blocks.
3. The user checks/edits the blocks in a table.
4. `matcher/slots.py` finds times when nobody is busy.
5. `app.py` shows a Mon–Fri grid with the shared free slots.

## Busy block format
Everything passes data around in this shape:
```json
{
  "name": "Terry",
  "busy": [
    {"day": "Mon", "start": "16:00", "end": "18:00"},
    {"day": "Tue", "start": "10:00", "end": "11:30"}
  ]
}
```
- `day`: Mon, Tue, Wed, Thu, Fri, Sat, Sun
- `start` / `end`: 24-hour "HH:MM"

## Project structure
```
app.py                     Streamlit UI
matcher/slots.py           free-slot logic
matcher/parser.py          LLM timetable parsing
data/sample_timetables.json  test timetables
tests/test_slots.py        tests for slots.py
```

## Task split
| Who | Owns | Files |
|---|---|---|
| Mannix | Free-slot logic + tests, merging everything | `matcher/slots.py`, `tests/` |
| Harry | LLM parsing (prompt, API call, turning the reply into busy blocks) | `matcher/parser.py` |
| Terry | UI: paste boxes, block editor table, weekly grid | `app.py` |
| Everyone | Demo video (2–3 min, say "College division"), Devpost write-up, AI-use disclosure | — |

## Timeline
- 21–24 Dec: slot logic + a basic grid using the sample timetables
- 7–12 Jan: parser and UI built
- 13–16 Jan: combine and upload to streamlit
- 17–18 Jan: demo video + Devpost
- Due: Tue 19 Jan, 9:00 AM Sydney

## Working together
- `git pull` before you start each time.
- Make a branch per feature: `git switch -c parser`
- Push it and open a pull request; someone else reviews before merging to `main`.
- Never commit API keys. Put them in a `.env` file (already gitignored).

## AI use
To be filled in before submission (Cosmo Hacks requires an AI-use disclosure).
