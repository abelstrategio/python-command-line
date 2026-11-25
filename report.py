import json

#logging errors into json file
def write_report(issue_groups, output_file):
    report = {
        "summary": {
            name: len(rows)
            for name, rows in issue_groups.items()
        },
        "issues": {
            name: json.loads(rows.to_json(orient="records"))
            for name, rows in issue_groups.items()
        },
    }

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)