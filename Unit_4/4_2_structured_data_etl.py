import csv, json, xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean
from pathlib import Path
from html import escape

def main():
    source=Path("students.csv")
    if not source.exists():
        rows=[["ID","Name","Branch","Score","Status"],
        ["1","Aarav","CSE",88,"Active"],["2","Meera","IT",76,"Active"],
        ["3","Kabir","CSE",92,"Active"],["4","Riya","ECE",67,"Active"],
        ["5","Dev","IT",81,"Active"],["6","Anaya","CSE",59,"Review"],
        ["7","Ishaan","ECE",73,"Active"],["8","Tara","IT",95,"Active"],
        ["9","Vihaan","CSE",84,"Active"],["10","Sara","ECE",78,"Active"]]
        with source.open("w",newline="",encoding="utf-8") as f: csv.writer(f).writerows(rows)
    with source.open(newline="",encoding="utf-8") as f: records=list(csv.DictReader(f))
    for r in records: r["Score"]=float(r["Score"])
    raw=input("Minimum score threshold (press Enter for 70): ").strip()
    threshold=float(raw) if raw else 70
    filtered=[r for r in records if r["Score"]>=threshold]
    groups=defaultdict(list)
    for r in records: groups[r["Branch"]].append(r["Score"])
    print("SUMMARY BY BRANCH")
    for branch,scores in sorted(groups.items()):
        print(f"{branch}: count={len(scores)}, mean={mean(scores):.2f}, min={min(scores)}, max={max(scores)}")
    with open("cleaned_students.json","w",encoding="utf-8") as f: json.dump(filtered,f,indent=4)
    root=ET.Element("Students")
    for row in filtered:
        student=ET.SubElement(root,"Student")
        for key,value in row.items(): ET.SubElement(student,key).text=str(value)
    ET.ElementTree(root).write("cleaned_students.xml",encoding="utf-8",xml_declaration=True)
    body="".join("<tr>"+"".join(f"<td>{escape(str(v))}</td>" for v in r.values())+"</tr>" for r in filtered)
    html=("<!doctype html><html><head><meta charset='utf-8'><title>Student Report</title>"
          "<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}"
          "th,td{border:1px solid #999;padding:9px}th{background:#e8eef7}</style></head>"
          "<body><h1>Filtered Student Report</h1><table><tr><th>ID</th><th>Name</th>"
          "<th>Branch</th><th>Score</th><th>Status</th></tr>"+body+"</table></body></html>")
    Path("student_report.html").write_text(html,encoding="utf-8")
    print(f"Records meeting threshold {threshold}: {len(filtered)}")
    print("Created JSON, XML and HTML reports.")

if __name__ == "__main__": main()
