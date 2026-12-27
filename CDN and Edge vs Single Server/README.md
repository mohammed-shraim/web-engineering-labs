# CDN and Edge vs Single Server
    
## Objective
Compare the same Lodash 4.17.21 JavaScript file from jsDelivr and one local HTTP origin.

## Requirements
- Python 3.10+; Google Chrome or Microsoft Edge.
- Internet connection to install aiohttp once. The CDN lab also requires internet during the measurement.

## Run on Windows
Open this folder and double-click `RUN.bat`, or open Command Prompt here:
```bat
python -m pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:8001** in the browser. On Linux/macOS, use `python3` instead of `python`. Stop the server with Ctrl+C in the terminal.

## Experiment
Click **Run 20 loads**. Each pair measures a public CDN and a local origin using the same file, ten trials each. Keep Chrome DevTools open (F12 > Network > Disable cache), inspect the file headers (x-cache / cf-cache-status) and timing, then click Save JSON. In a second terminal run `python distance.py` (or `python distance.py`) to record ping results. If the CDN blocks ICMP, use `tracert cdn.jsdelivr.net` on Windows or `traceroute cdn.jsdelivr.net` on Linux; compare against 127.0.0.1. Do not invent blocked measurements.

## Source files
app.py: local server; index.html: test page; lodash.min.js: identical pinned open-source file; distance.py: ping test. The file retains its original MIT notice.

## Measurement notes
The origin is local for a straightforward classroom demo; it is not a remote single server. Browser cache is bypassed; CDN-side cache may still hit.
The Results folder includes the final measurements and screenshots from the student's own Windows PC, captured on 27 December 2026. New runs may produce different timings. The Windows ping test has been completed: CDN average 4 ms, local loopback <1 ms, 0% packet loss for both. See Results/ping.txt and Results/ping-screenshot.webp for the actual student test.

## Git repository
- [Coursework repository](https://github.com/mohammed-shraim/web-engineering-labs)
- [This lab source and results](https://github.com/mohammed-shraim/web-engineering-labs/tree/main/CDN%20and%20Edge%20vs%20Single%20Server)

The repository is private. The instructor requires authorized access.
