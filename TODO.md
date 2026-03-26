# Project TODO - Progress Tracker

## Current Task: Rectify terminal error - COMPLETE ✅
- [x] Step 1: Install dependencies (pip install -r requirements.txt)
- [x] Step 2: Copy .env.example to .env and configure keys
- [x] Step 3: Start MongoDB and Ollama services (warnings non-fatal)
- [x] Step 4: Test `python run.py` runs without import errors
- [x] Step 5: Verify app at http://localhost:5001/dashboard/

Terminal error fixed. App running on http://localhost:5001/


## Approved Plan: Fix export route import error
- [x] Step 1: Create TODO.md with steps
- [x] Step 2: Edit app/routes/export.py - add render_template to imports
- [x] Step 3: Test /export/ loads without NameError (log: 200 OK)
- [ ] Step 4: Optional - Fix pandas install for CSV exports (/export/iocs.csv etc.)
- [ ] Step 5: Complete

## Original TODO
## Setup Steps
1. Install dependencies: `pip install -r requirements.txt`
2. Install MongoDB (brew install mongodb-community on Mac, or download for Windows).
3. Copy .env.example to .env and add your API keys.
4. Install Ollama: https://ollama.com, then `ollama pull llama3`
5. Start MongoDB service.
6. Run: `python run.py`
7. Open http://localhost:5001/dashboard/

## Completed Steps
- [x] Project structure and requirements.txt
- [x] Flask app and MongoDB connection
- [x] Threat feeds puller
- [x] Lookup endpoints for IP/domain
- [x] Dashboard templates with Chart.js viz
- [x] Cyber-only AI Agent (Ollama + filter)

## Complete
Project ready. Add tags in lookup (extend form), export at /export/iocs.csv.

Advanced: Add WebSockets for live updates.

