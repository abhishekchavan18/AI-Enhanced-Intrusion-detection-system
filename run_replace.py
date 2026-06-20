import os
import re
from docx import Document

workspace_dir = r"d:\AI-Enhanced-Intrusion-detection-system"

def replace_in_docx(file_path):
    try:
        doc = Document(file_path)
        modified = False
        
        # Replace in paragraphs
        for para in doc.paragraphs:
            if "Kajal Sardar Sankapal" in para.text:
                # Replace in runs to preserve formatting
                for run in para.runs:
                    if "Kajal Sardar Sankapal" in run.text:
                        run.text = run.text.replace("Kajal Sardar Sankapal", "Abhishek Chavan")
                        modified = True
                    elif "Kajal" in run.text:
                        run.text = run.text.replace("Kajal", "Abhishek")
                        modified = True
                    elif "Sardar" in run.text:
                        run.text = run.text.replace("Sardar", "")
                        modified = True
                    elif "Sankapal" in run.text:
                        run.text = run.text.replace("Sankapal", "Chavan")
                        modified = True
                # Clean up any extra spaces that might result from replacing middle name
                para.text = re.sub(r'\s+', ' ', para.text).strip()
        
        # Replace in tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if "Kajal Sardar Sankapal" in cell.text:
                        for para in cell.paragraphs:
                            for run in para.runs:
                                if "Kajal Sardar Sankapal" in run.text:
                                    run.text = run.text.replace("Kajal Sardar Sankapal", "Abhishek Chavan")
                                    modified = True
                        
        if modified:
            doc.save(file_path)
            print(f"[SUCCESS] Replaced name in DOCX: {file_path}")
        else:
            print(f"[INFO] No matches found in DOCX: {file_path}")
    except Exception as e:
        print(f"[ERROR] Failed to process DOCX {file_path}: {e}")

def replace_in_text(file_path):
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        
        modified = False
        # Check and replace
        if "manishpawar2002" in content:
            content = content.replace("manishpawar2002", "abhishekchavan")
            modified = True
        if "manishpawar" in content:
            content = content.replace("manishpawar", "abhishekchavan")
            modified = True
        if "manish" in content:
            content = content.replace("manish", "abhishek")
            modified = True
        if "pawar" in content:
            content = content.replace("pawar", "chavan")
            modified = True
        if "Kajal Sardar Sankapal" in content:
            content = content.replace("Kajal Sardar Sankapal", "Abhishek Chavan")
            modified = True
            
        if modified:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"[SUCCESS] Replaced name in text file: {file_path}")
    except Exception as e:
        print(f"[ERROR] Failed to process text file {file_path}: {e}")

def run_replace():
    for root, dirs, files in os.walk(workspace_dir):
        if any(ignored in root for ignored in ["venv", "env", "ids_env", ".git", ".idea", "node_modules"]):
            continue
        for file in files:
            file_path = os.path.join(root, file)
            # Skip python scripts we created
            if file in [
                "scan_workspace.py", "print_info.py", "find_all_names.py",
                "inspect_docx_names.py", "inspect_runs.py", "inspect_headers_footers.py",
                "inspect_demo_link.py", "list_all_files.py", "run_replace.py"
            ]:
                continue
            ext = os.path.splitext(file)[1].lower()
            if ext == ".docx":
                if "~$" in file:
                    continue
                replace_in_docx(file_path)
            elif ext in [".txt", ".py", ".html", ".css", ".js", ".md", ".json", ".ipynb"]:
                replace_in_text(file_path)

if __name__ == "__main__":
    run_replace()
