# 🐍 Python Virtual Environment Setup Guide

---

# ⚡ Step 1 — Create Virtual Environment

## Mac/Linux

```bash
python3 -m venv venv
```

## Windows

```bash
python -m venv venv
```

---

# 🔍 Command Breakdown

```bash
python3 -m venv venv
```

| Part | Meaning |
|---|---|
| python3 | Run Python |
| -m | Run module |
| venv | Virtual environment module |
| venv | Environment folder name |

---

# 📁 Folder Structure

```bash
myproject/
│
├── venv/
```

---

# 🚀 Step 2 — Activate Virtual Environment

## Mac/Linux

```bash
source venv/bin/activate
```

## Windows CMD

```bash
venv\Scripts\activate
```

## Windows PowerShell

```bash
.\venv\Scripts\Activate.ps1
```

---

# ✅ Successful Activation

You will see:

```bash
(venv)
```

Example:

```bash
(venv) MacBook-Pro myproject %
```

---

# 📦 Step 3 — Install Packages

Example:

```bash
pip install streamlit
```

---

# 📋 Check Installed Packages

```bash
pip list
```

---

# 🧠 Common Commands Summary

| Task | Command |
|---|---|
| Create venv | `python3 -m venv venv` |
| Activate | `source venv/bin/activate` |
| Install package | `pip install package_name` |
| Save dependencies | `pip freeze > requirements.txt` |
| Install dependencies | `pip install -r requirements.txt` |
| Deactivate | `deactivate` |

---

# 🔥 Full Example Workflow

## Create project

```bash
mkdir django-project
cd django-project
```

## Create virtual environment

```bash
python3 -m venv venv
```

## Activate environment

```bash
source venv/bin/activate
```

## Install Django

```bash
pip install django
```

## Create Django project

```bash
django-admin startproject myproject .
```

## Run server

```bash
python manage.py runserver
```

---

# 🎯 Why Developers Use Virtual Environments

| Benefit | Explanation |
|---|---|
| Isolation | Separate project dependencies |
| Clean System | Avoid global package pollution |
| Collaboration | Easy sharing with requirements.txt |
| Professional Workflow | Industry standard |

---

# ✅ Final Notes

Virtual environments are one of the most important concepts in Python development.

Almost every professional Python project uses:
- `venv`
- `pip`
- `requirements.txt`

Learning this early will make your workflow much cleaner and more professional.

```