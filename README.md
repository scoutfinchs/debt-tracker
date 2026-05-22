# Debt Tracker

A lightweight, single-file debt tracker that runs locally in your browser. No accounts, no subscriptions, no cloud — your data stays on your machine.

![Pastel blue UI with debt cards showing balance, progress, and due dates](https://placehold.co/800x400?text=Debt+Tracker+Preview)

## Features

- **Track multiple debts** — car loans, personal loans, credit cards, and more
- **Monthly Payment Plan** — see exactly what you owe each month and when each debt is paid off
- **Income & DTI tracker** — set your monthly income to see your debt-to-income ratio and cash left after payments
- **Cross-device sync** — open on your phone and Mac at the same time over WiFi (shared `data.json`)
- **Transaction history** — log payments and new charges per debt
- **Visual status** — overdue, due soon, and on-track badges with color-coded cards
- Philippine Peso (₱) currency

## Getting Started

### Requirements
- Python 3 (comes pre-installed on Mac)

### Run it

```bash
python3 server.py
```

Then open your browser to:
```
http://localhost:8123/debt-tracker.html
```

### Open on your iPhone (same WiFi)

1. Find your Mac's local IP — go to **System Settings → Wi-Fi → Details**
2. On your iPhone browser, go to:
   ```
   http://YOUR_MAC_IP:8123/debt-tracker.html
   ```
   Example: `http://192.168.1.10:8123/debt-tracker.html`

Both devices share the same data in real time.

## Project Structure

```
debt-tracker.html   # The full app (HTML + CSS + JS, single file)
index.html          # Same file — served as default by the Python server
server.py           # Local HTTP server with /api/data endpoint
data.json           # Auto-created on first save (gitignored — stays local)
```

## Data & Privacy

All data is stored in `data.json` on your machine. It is listed in `.gitignore` and will never be committed or pushed to GitHub.

## Claude Code

This project includes a `.claude/launch.json` config. If you use [Claude Code](https://claude.ai/code), you can launch the server and open the app in one click from the sidebar.
