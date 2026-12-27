# Timeouts Retries and Fallback
    
## Objective
Compare 20 unprotected requests and 20 protected requests against a repeatable fault simulation.

## Requirements
- Python 3.10+; Google Chrome or Microsoft Edge.
- Internet connection to install aiohttp once. The CDN lab also requires internet during the measurement.

## Run on Windows
Open this folder and double-click `RUN.bat`, or open Command Prompt here:
```bat
python -m pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:8002** in the browser. On Linux/macOS, use `python3` instead of `python`. Stop the server with Ctrl+C in the terminal.

## Experiment
Click **Run 40 requests**, wait for the summary. Keep DevTools open, open Network and choose Offline; click **Test last value** and observe the last successful reading. Set Network back to No throttling / Online. Save the JSON and capture the Network and result screenshots.

## Source files
app.py: deterministic HTTP 503/delay endpoint; index.html: fetch, AbortController, retry loop and remembered result.

## Measurement notes
Six initial failures out of twenty, including ID 18 which fails all attempts. Protected mode allows one original attempt plus three retries. Fallback is old data, not a fresh success.
The Results folder includes the final measurements and screenshots from the student's own Windows PC, captured on 27 December 2026. New runs may produce different timings.

## Git repository
- [Coursework repository](https://github.com/mohammed-shraim/web-engineering-labs)
- [This lab source and results](https://github.com/mohammed-shraim/web-engineering-labs/tree/main/Timeouts%20Retries%20and%20Fallback)

The repository is private. The instructor requires authorized access.
