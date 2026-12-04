# CodexModel

A Selenium Page Object Model project using Behave (Python's Gherkin/Cucumber-style BDD framework) to purchase the Nexus 6 on the Demoblaze demo store.

## Setup

```powershell
cd CodexModel
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Install Chrome or Chromium. Selenium Manager will locate or download the matching driver when the scenario starts.

## Run

```powershell
behave
```

Set `HEADLESS=true` to run without a visible browser. The sample order uses clearly fictional test data; Demoblaze is a public demo site, so the run submits a test purchase to that site.

On success, Behave prints the order ID and confirmation message from the site's purchase alert.
