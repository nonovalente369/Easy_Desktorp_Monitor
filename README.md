# LIGHTWEIGHT WINDOWS ACTIVITY MONITOR 🖥️

A simple Python script that tracks which window you are actively using on your computer. It runs in the background and saves a neat log of your screen activity!

## 🚀 Features

*   **Real-time Tracking:** Watches and logs exactly when you switch to a new program.
*   **Clean Logs:** Ignores invisible windows and blank screens when you switch apps.
*   **Switch Counter:** Keeps a running scoreboard of how many times you change your focus.
*   **Safe Saving:** Safely saves all your data to a `.json` file the exact moment you press `Ctrl+C` to stop it.

## 🛠️ Requirements

*   Python 3 installed
*   Windows PC (This script relies on Windows tools to work, so it won't work on Mac)
*   *No external libraries needed!* It only uses built-in Python tools (`time`, `json`, `ctypes`, `datetime`).

## 📖 How it Works

The script runs in a loop and does three simple things:
1.  **Asks Windows:** It talks directly to your computer to find out which window is currently active.
2.  **Reads the Title:** It uses a tiny memory container to grab the name of that window (like "Google Chrome" or "Spotify").
3.  **Logs the Switch:** Every half-second, it checks your screen. If you switched to a completely different window, it adds 1 to the scoreboard and records the time!

## 🚦 Usage

Open your terminal, copy/paste the commands below to download the folder, and run the script:

```bash
git clone [https://github.com/nonovalente369/Easy_Desktorp_Monitor.git](https://github.com/nonovalente369/Easy_Desktorp_Monitor.git)
cd Easy_Desktorp_Monitor
python Easy_Desktorp_Monitoring.py
