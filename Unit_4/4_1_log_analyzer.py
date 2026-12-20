from collections import Counter
from datetime import datetime
from pathlib import Path
import re

def main():
    log=Path("server.log")
    if not log.exists():
        levels=["INFO","WARNING","ERROR"]
        messages=["User login successful","Database connection established","Disk space running low",
                  "Invalid password attempt","Backup completed successfully","Network timeout",
                  "Application started","File upload completed","Payment service unavailable","Cache refreshed"]
        with log.open("w",encoding="utf-8") as f:
            for i in range(20):
                f.write(f"2026-12-{i+1:02d} 09:{i:02d}:00 {levels[i%3]} {messages[i%10]}\n")
    text=log.read_text(encoding="utf-8")
    lines=text.splitlines()
    words=re.findall(r"\b[\w'-]+\b",text.lower())
    counts=Counter()
    for line in lines:
        for level in ("INFO","WARNING","ERROR"):
            if f" {level} " in line: counts[level]+=1; break
    report=["SERVER LOG ANALYSIS REPORT",f"Total lines: {len(lines)}",
            f"Total words: {len(words)}",f"Total characters: {len(text)}","Severity counts:"]
    report += [f"{level}: {counts[level]}" for level in ("INFO","WARNING","ERROR")]
    report += ["Top 5 frequent words:"]+[f"{w}: {n}" for w,n in Counter(words).most_common(5)]
    Path("report.txt").write_text("\n".join(report)+"\n",encoding="utf-8")
    with open("audit.txt","a",encoding="utf-8") as f:
        f.write(f"Executed at {datetime.now().isoformat(timespec='seconds')}\n")
    print("\n".join(report)); print("Saved report.txt and audit.txt")

if __name__ == "__main__": main()
