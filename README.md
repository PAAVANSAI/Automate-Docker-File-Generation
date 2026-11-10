# AI Dockerfile Generator

An automated script that scans your project folder and uses local AI (**Ollama**) to generate a production-ready `Dockerfile`.

---

## What It Does

1. **Reads your project folder** (`./my_project`) to see what files exist (e.g., Python, Node.js, etc.).
2. **Asks local Ollama AI** (`codellama`) to write a complete `Dockerfile` matching those files.
3. **Saves the `Dockerfile`** directly inside your project folder.

---

## Quick Start (Just 2 Steps)

### 1. Make sure Ollama is running
Ollama needs to be open with the `codellama` model:
```bash
ollama run codellama
```

### 2. Run the Script
- Open [`generate_dockerfile.py`](generate_dockerfile.py) and **click the Run / Play button** (▶) in the top-right corner of your editor.
- Or run it from the terminal:
  ```bash
  python generate_dockerfile.py
  ```

That's it! Your `Dockerfile` will appear in `my_project/Dockerfile`.

---

## How to Use With Your Own Project

1. Put your app files inside the `my_project` folder (or change `project_folder = "./my_project"` in [`generate_dockerfile.py`](generate_dockerfile.py) to point to your project).
2. Run the script.
