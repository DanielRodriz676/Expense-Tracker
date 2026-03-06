# 🧠 Backend Project — Task Tracker CLI

https://roadmap.sh/projects/expense-tracker

## ⚙️ Requirements

To run this project, you need **Python 3.13** or you can use **uv**.

- Option 1: Install Python 3.13 normally
- Option 2 (recommended): Use **uv** to manage the virtual environment and dependencies

> ⚠️ Make sure Python has access to the standard libraries.

---

## 📦 Local Installation with `uv`

### 1️⃣ Inside the project directory

```bash
uv venv
```

---

### 2️⃣ Activate the virtual environment

#### Linux / macOS

```bash
source .venv/bin/activate
```

#### Windows

```powershell
.venv\Scripts\activate
```

---

### 3️⃣ Install the project in editable mode

```bash
uv pip install -e .
```

This allows code changes to be reflected immediately in the CLI.

---

## 🖥️ CLI Usage

### ➕ Add a expense

```bash
check add "description" "amount"
```

---

### ✏️ Show summary

```bash
todo summary "optional month"
```

---

### 📋 List all expenses

```bash
todo s_list
```

---

### ❌ Remove a expenses

```bash
todo delete 1
```

---
