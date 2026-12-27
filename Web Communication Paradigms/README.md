# Web Communication Paradigms
    
## Objective
Compare REST polling, Server-Sent Events (SSE) and WebSocket for one 12-update score service.

## Requirements
- Python 3.10+; Google Chrome or Microsoft Edge.
- Internet connection to install aiohttp once. The CDN lab also requires internet during the measurement.

## Run on Windows
Open this folder and double-click `RUN.bat`, or open Command Prompt here:
```bat
python -m pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:8004** in the browser. On Linux/macOS, use `python3` instead of `python`. Stop the server with Ctrl+C in the terminal.

## Experiment
Open DevTools Network, click **Compare 3 methods**, wait about 20 seconds, and save results. REST issues nine requests; SSE and WebSocket each use one connection. Inspect Fetch/XHR, EventStream and WS entries.

## Source files
app.py: one score producer and three communication routes; index.html: clients, counters and latency measurement.

## Measurement notes
The byte counter records received JSON text only; it excludes HTTP headers, SSE framing, WebSocket framing and setup request. Latency is server timestamp to unique client receipt.
The Results folder includes the final measurements and screenshots from the student's own Windows PC, captured on 27 December 2026. New runs may produce different timings.

## Git repository
- [Coursework repository](https://github.com/mohammed-shraim/web-engineering-labs)
- [This lab source and results](https://github.com/mohammed-shraim/web-engineering-labs/tree/main/Web%20Communication%20Paradigms)

The repository is private. The instructor requires authorized access.
