# Pratish patel (RU-25-11002)
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape
from statistics import mean

CSV_PATH = "students.csv"
JSON_PATH = "students.json"
XML_PATH = "students.xml"
HTML_PATH = "students.html"
SCORE_THRESHOLD = 60

# 1. Create CSV file (10 records with ID, Name, Branch, Score, Status)
students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Rahul", "ECE", 72, "Pass"],
    [3, "Priya", "CSE", 92, "Pass"],
    [4, "Neha", "IT", 45, "Fail"],
    [5, "Rohan", "ECE", 65, "Pass"],
    [6, "Anjali", "IT", 88, "Pass"],
    [7, "Vikas", "CSE", 55, "Fail"],
    [8, "Sneha", "ECE", 35, "Fail"],
    [9, "Karan", "IT", 78, "Pass"],
    [10, "Pooja", "CSE", 95, "Pass"],
]

with open(CSV_PATH, "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows(students)

# 2. Extract: Read CSV and normalize types
records = []
with open(CSV_PATH, "r", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        records.append({
            "ID": int(row["ID"]),
            "Name": row["Name"].strip(),
            "Branch": row["Branch"].strip(),
            "Score": int(row["Score"]),
            "Status": row["Status"].strip(),
        })

# 3. Transform: Summary statistics (overall + single-pass per branch)
scores = [r["Score"] for r in records]
summary = {
    "total_records": len(records),
    "mean": round(mean(scores), 2),
    "min": min(scores),
    "max": max(scores),
    "threshold": SCORE_THRESHOLD,
}

grouped_scores = defaultdict(list)
for r in records:
    grouped_scores[r["Branch"]].append(r["Score"])

group_stats = {
    branch: {
        "count": len(vals),
        "mean": round(mean(vals), 2),
        "min": min(vals),
        "max": max(vals),
    }
    for branch, vals in sorted(grouped_scores.items())
}

print("----- SUMMARY STATISTICS -----")
print(f"Total Students: {summary['total_records']}")
print(f"Average Score:  {summary['mean']}")
print(f"Minimum Score:  {summary['min']}")
print(f"Maximum Score:  {summary['max']}")

print("\n----- BRANCH-WISE SUMMARY -----")
for branch, stats in group_stats.items():
    print(
        f"{branch}: count={stats['count']}, mean={stats['mean']}, "
        f"min={stats['min']}, max={stats['max']}"
    )

# Filter records meeting the threshold
cleaned = [r for r in records if r["Score"] >= SCORE_THRESHOLD]

print(f"\n----- FILTERED RECORDS (Score >= {SCORE_THRESHOLD}) -----")
for r in cleaned:
    print(r)

# 4. Load: Export JSON (styled/structured with metadata + cleaned records)
json_payload = {
    "summary": summary,
    "branch_stats": group_stats,
    "records": cleaned,
}
with open(JSON_PATH, "w", encoding="utf-8") as file:
    json.dump(json_payload, file, indent=4)

# 5. Load: Export formatted XML
root = ET.Element("StudentsReport", threshold=str(SCORE_THRESHOLD))
students_el = ET.SubElement(root, "Students")

for r in cleaned:
    student_el = ET.SubElement(students_el, "Student")
    for key, value in r.items():
        ET.SubElement(student_el, key).text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write(XML_PATH, encoding="utf-8", xml_declaration=True)

# 6. Load: Export HTML report
rows_html = "\n".join(
    f"""        <tr>
            <td>{r['ID']}</td>
            <td>{escape(r['Name'])}</td>
            <td>{escape(r['Branch'])}</td>
            <td>{r['Score']}</td>
            <td class="{escape(r['Status'].lower())}">{escape(r['Status'])}</td>
        </tr>"""
    for r in cleaned
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Student Performance Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f9; color: #1f2937; }}
        h2 {{ color: #0f2942; text-align: center; }}
        .meta {{ text-align: center; margin-bottom: 20px; color: #4b5563; }}
        table {{ border-collapse: collapse; width: 80%; margin: auto; background: #fff; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }}
        th {{ background: #0f2942; color: #fff; }}
        td, th {{ border: 1px solid #d1d5db; padding: 10px 14px; text-align: center; }}
        tr:nth-child(even) {{ background: #f9fafb; }}
        .pass {{ color: #15803d; font-weight: bold; }}
        .fail {{ color: #b91c1c; font-weight: bold; }}
    </style>
</head>
<body>
    <h2>Student Performance Report (Score &ge; {SCORE_THRESHOLD})</h2>
    <p class="meta">
        Total: {summary['total_records']} | Mean: {summary['mean']} |
        Min: {summary['min']} | Max: {summary['max']} | Passed Exported: {len(cleaned)}
    </p>
    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Branch</th>
            <th>Score</th>
            <th>Status</th>
        </tr>
{rows_html}
    </table>
</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as file:
    file.write(html)

print("\nExported:", CSV_PATH, JSON_PATH, XML_PATH, HTML_PATH)