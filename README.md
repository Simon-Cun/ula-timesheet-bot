# UCR Timesheet Auto-Filler

This project is a Python automation script that fills out the UCR biweekly timesheet using Playwright. It logs into the UCR timekeeping portal, waits for Duo authentication, and automatically enters predefined work hours for selected weekdays.

The script is designed to reduce repetitive manual data entry while remaining easy to customize.

---

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

---

### 2. Create a Virtual Environment (Recommended)

Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install playwright
playwright install
```

The second command installs the required browser binaries.

---

## Running the Script

Start the script with:

```bash
python your_script_name.py
```

You will be prompted to enter:

- Your UCR NetID  
- Your password (hidden input)

After signing in:

1. Approve the Duo push notification on your device.
2. Wait while the script fills out the configured days.
3. When finished, press ENTER in the terminal to close the browser.

---

## Customizing Your Schedule

The schedule is defined in the script as a dictionary:

```python
schedule = {
    "MONDAY": [
        ("09:00", "am", "10:00", "am"),
        ("12:00", "pm", "01:00", "pm"),
    ],
    "WEDNESDAY": [
        ("09:00", "am", "11:00", "am"),
        ("01:00", "pm", "03:00", "pm"),
    ],
    "THURSDAY": [
        ("09:00", "am", "11:00", "am"),
    ],
}
```

Modify the days and time ranges to match your own work schedule.

Each entry follows this format:

```python
("HH:MM", "am/pm", "HH:MM", "am/pm")
```

---

## Notes

- The script runs in visible mode (`headless=False`) so you can monitor its behavior.
- If the timesheet website changes its structure, selectors may need to be updated.
- Use responsibly and ensure compliance with your employer’s and university’s policies.

---

## Optional Improvements

You may consider adding:

- Environment variable login support (instead of typing credentials)
- A `.env` setup section
- A `requirements.txt` file
