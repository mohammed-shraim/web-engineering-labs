# WebAssembly
    
## Objective
Run the same RGBA grayscale filter in JavaScript and WebAssembly over three image sizes.

## Requirements
- Python 3.10+; Google Chrome or Microsoft Edge.
- Internet connection to install aiohttp once. The CDN lab also requires internet during the measurement.

## Run on Windows
Open this folder and double-click `RUN.bat`, or open Command Prompt here:
```bat
python -m pip install -r requirements.txt
python app.py
```
Open **http://127.0.0.1:8005** in the browser. On Linux/macOS, use `python3` instead of `python`. Stop the server with Ctrl+C in the terminal.

## Experiment
Click **Benchmark**, inspect the original and grayscale images, and save the result. The dashboard verifies that outputs are identical. DevTools Network shows the .wasm file. The compiled binary is included; no compiler is required to run it. To rebuild after editing the WAT source, install WABT and run `wat2wasm grayscale.wat -o grayscale.wasm`.

## Source files
app.py: simple static server; grayscale.wat: human-readable WebAssembly code; grayscale.wasm: compiled module; index.html: JavaScript filter, visual demo and benchmark.

## Measurement notes
30 repetitions per dimension after warm-up. The JS and WASM compute-only times exclude the input reset. WASM + copies includes transfer into and out of linear memory.
The Results folder includes the final measurements and screenshots from the student's own Windows PC, captured on 27 December 2026. New runs may produce different timings.

## Git repository
- [Coursework repository](https://github.com/mohammed-shraim/web-engineering-labs)
- [This lab source and results](https://github.com/mohammed-shraim/web-engineering-labs/tree/main/WebAssembly)

The repository is private. The instructor requires authorized access.
