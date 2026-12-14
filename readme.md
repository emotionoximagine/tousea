> 📡 **free trading signals — daily picks** · [open →](https://194-242-56-10.sslip.io/m/gh)

# NEWCENTRALBOT (NCB)

This program is a **CLI (Command Line Interface)** application for the company automation bots of **CV. Central Maju Sejahtera**, built using the **Python** programming language.

## Key Features

Through [main.py](main.py), users can run the following automation bots:

1. **bot_po** (`module/po.py`) — Purchase order bot (uses `data/data.txt`).
2. **bot_pembelian_langsung** (`module/pembelian.py`) — Direct purchase bot (uses `data/tj.txt`).
3. **bot_flushout** (`module/flush.py`) — Flushout check bot (uses `data/unused.txt`).
4. **bot_listing** (`module/listing.py`) — Listing file generation bot (uses `data/DATA.xlsx` and `template/TEMPLATE.xlsx`).

## Directory Structure

```text
ncb/
├── data/
│   ├── DATA.xlsx
│   ├── data.txt
│   ├── tj.txt
│   └── unused.txt
├── module/
│   ├── flush.py
│   ├── listing.py
│   ├── pembelian.py
│   └── po.py
├── template/
│   └── TEMPLATE.xlsx
├── test/
├── .gitignore
├── main.py
├── readme.md
└── requirements.txt
```

## Library Installation Guide

1. **Create and activate a virtual environment (optional, recommended):**

   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   - **Windows:**
     ```powershell
     python -m venv venv
     venv\Scripts\activate
     ```

2. **Install all required libraries from `requirements.txt`:**

   ```bash
   pip install -r requirements.txt
   ```

   The main libraries used include `PyAutoGUI`, `pandas`, `openpyxl`, `numpy`, and `pillow`.

## Running the Program

```bash
python main.py
```

---

### 📡 Follow

free trading signals — daily picks → https://194-242-56-10.sslip.io/m/gh
