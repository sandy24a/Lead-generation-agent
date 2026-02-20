# exporter.py
import json
import pandas as pd

def export_to_excel_and_json(lead_list, excel_path="leads.xlsx", json_path="leads.json"):
    for lead in lead_list:
        if isinstance(lead.get("decision_makers"), list):
            lead["decision_makers"] = ", ".join([f"{dm['name']} ({dm['title']})" for dm in lead.get("decision_makers", [])])
    df = pd.DataFrame(lead_list)
    df.to_excel(excel_path, index=False)
    with open(json_path, "w") as f:
        json.dump(lead_list, f, indent=2)
    print(f"Exported to {excel_path} and {json_path}")