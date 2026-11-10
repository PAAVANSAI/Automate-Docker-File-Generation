import os
import re
import sys
import requests

project_folder = "./my_project"      # <-- change this to your project path

if not os.path.isdir(project_folder):
    print(f"Error: Directory '{project_folder}' not found.")
    sys.exit(1)

files = os.listdir(project_folder)
if not files:
    print(f"Warning: '{project_folder}' is empty. Add your project files first.")

files_summary = "\n".join(files)

prompt = f"""Here are the files in my project:
{files_summary}
Write a complete, production-ready Dockerfile for this project.
Return only the Dockerfile content inside a code block."""

print(f"Sending request to Ollama (model: codellama) for '{project_folder}'...")

try:
    response = requests.post("http://localhost:11434/api/generate", json={
        "model": "codellama",
        "prompt": prompt,
        "stream": False
    }, timeout=120)
    response.raise_for_status()
except requests.exceptions.ConnectionError:
    print("\nError: Could not connect to Ollama at http://localhost:11434.")
    print("Please ensure the Ollama service is running (start Ollama or run 'ollama serve').")
    sys.exit(1)
except Exception as e:
    print(f"\nError communicating with Ollama: {e}")
    sys.exit(1)

raw_output = response.json().get("response", "")

# Extract Dockerfile content if enclosed in markdown code fences
match = re.search(r"```(?:dockerfile|docker)?\s*(.*?)\s*```", raw_output, re.DOTALL | re.IGNORECASE)
dockerfile_content = match.group(1).strip() if match else raw_output.strip()

dockerfile_path = os.path.join(project_folder, "Dockerfile")
with open(dockerfile_path, "w", encoding="utf-8") as f:
    f.write(dockerfile_content + "\n")

print(f"Dockerfile created successfully at: {dockerfile_path}")

