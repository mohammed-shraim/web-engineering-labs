# Micro-Frontends
    
## Objective
Build one shell composed of three Web Components served by three independent HTTP apps and compare against a single JS bundle.

## Requirements
- Python 3.10+; Google Chrome or Microsoft Edge.
- Internet connection to install aiohttp once. The CDN lab also requires internet during the measurement.

## Run on Windows
Open this folder and double-click `RUN.bat`, or open Command Prompt here:
```bat
python -m pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:8003** in the browser. On Linux/macOS, use `python3` instead of `python`. Stop the server with Ctrl+C in the terminal.

## Experiment
Use **Show shell** and **Show monolith** first. In DevTools Network, enable Disable cache. Click **Compare 10 loads each** and Save JSON. Inspect three component script requests against the one monolithic JS script. To run modules independently instead of launching all at once, start four terminal windows with `python app.py menu`, `python app.py course`, `python app.py notice` and `python app.py shell`.

## Source files
app.py: one shell and three module services; components/: independent component source; shell.html and monolith.html: identical UI; monolith.js: merged code; index.html: benchmark.

## Measurement notes
The services run independently on ports 8011, 8012 and 8013, hosted on one machine rather than three public servers.
The Results folder includes the final measurements and screenshots from the student's own Windows PC, captured on 27 December 2026. New runs may produce different timings.

## Git repository
- [Coursework repository](https://github.com/mohammed-shraim/web-engineering-labs)
- [This lab source and results](https://github.com/mohammed-shraim/web-engineering-labs/tree/main/Micro-Frontends)

The repository is private. The instructor requires authorized access.
