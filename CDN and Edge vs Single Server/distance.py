# Run after starting app.py. Windows or Linux ping; no administrator needed on Windows.
import platform, shutil, subprocess
from pathlib import Path
exe=shutil.which("ping")
lines=[]
for host in ["cdn.jsdelivr.net","127.0.0.1"]:
    if not exe:
        lines.append(f"{host}: ping command unavailable on this machine")
        continue
    command=[exe, "-n" if platform.system()=="Windows" else "-c", "4", host]
    try:
        proc=subprocess.run(command,capture_output=True,text=True,timeout=30,errors="replace")
        lines.append(host+"\n"+proc.stdout+proc.stderr)
    except subprocess.TimeoutExpired:
        lines.append(host+": ping timed out")
result="\n\n".join(lines)
print(result)
(Path(__file__).resolve().parent/"Results"/"ping.txt").write_text(result,encoding="utf-8")
