# Selenium Web UI Automation Testing — SauceDemo

![Tests](https://img.shields.io/badge/tests-24%20passed-157347) ![Python](https://img.shields.io/badge/Python-3.14.7-346ba6) ![Selenium](https://img.shields.io/badge/Selenium-4.52.0-209b70)

A functional and basic UI test automation project for [SauceDemo](https://www.saucedemo.com/) using **Python, Selenium WebDriver, Pytest and the Page Object Model (POM)**.

## Project author and training

- **Prepared by:** Sanjeev Parajuli
- **Training:** Quality Assurance Training with AI (2.5 months; completed October 2026)
- **Institute:** Mindrisers Institute of Technology, Putalisadak, Kathmandu, Nepal
- **Instructor:** Sachin Budhathoki
- **Submission date:** 30 November 2026
- **Contact:** sanjeevparajuli52@gmail.com
- **Repository:** https://github.com/parajulisanjeev/Selenium-UI-Automation

## Verified execution (27 November 2026)

| Measure | Recorded result |
|---|---:|
| Automated test cases | 24 |
| Passed | 24 |
| Failed / skipped / errors | 0 / 0 / 0 |
| Suite time | 49.12 seconds (terminal); 00:00:49 (HTML) |
| Runtime | macOS 27.2.1 arm64; Python 3.14.7 |
| Automation packages | Selenium 4.52.0; Pytest 9.2.0; pytest-html 4.2.0 |

The recorded report verifies the *selected test cases* only; it is not a guarantee that the entire application is defect-free.

## Test coverage

| Module | Cases | Scenarios |
|---|---:|---|
| Login | 4 | Valid/invalid authentication; username/password required |
| Inventory and sorting | 5 | Inventory heading, six products, price/name data, two price sorts |
| Shopping cart | 5 | Add one/two items, verify details, remove one/all items |
| Checkout | 5 | Successful order, required fields, price summary arithmetic |
| Navigation and UI | 5 | Menu, logout, visible controls and product cards |
| **Total** | **24** | **24 passed on 27 Nov 2026** |

## Project structure

```text
Selenium-UI-Automation/
├── pages/                 # Page Object Model classes
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── navigation_page.py
│   └── __init__.py
├── tests/                 # Pytest test cases
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_navigation_ui.py
├── reports/
│   └── final_test_report.html
├── screenshots/
│   ├── tests_passed.png
│   └── terminal_screenshot.png
├── conftest.py            # Chrome WebDriver fixture
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements and setup

Install Python and Google Chrome. Selenium Manager ordinarily downloads/locates the corresponding ChromeDriver automatically. Use a reliable internet connection to access the practice website.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run automated tests

```bash
python -m pytest -v tests/
```

Generate a self-contained HTML report:

```bash
python -m pytest -v tests/ --html=reports/final_test_report.html --self-contained-html
```

Open `reports/final_test_report.html` in a browser. The committed HTML report is the recorded execution from November 27, 2026.

## Architecture and quality checks

- `conftest.py` creates a fresh Chrome WebDriver session per test and closes it after the test.
- `pages/` encapsulates Selenium locators and actions; `tests/` contains assertions.
- Explicit waits reduce flaky timing failures during navigation and dynamic cart updates.
- Assertions check displayed messages, product counts and prices, cart content, form validation, sorting, order confirmation and totals.
- SauceDemo's public demonstration credentials (`standard_user` / `secret_sauce`) are used in tests; these are not private account credentials.

## Evidence and documentation

- **Original HTML report:** [`reports/final_test_report.html`](reports/final_test_report.html)
- **Terminal screenshot:** [`screenshots/terminal_screenshot.png`](screenshots/terminal_screenshot.png)
- **HTML result screenshot:** [`screenshots/tests_passed.png`](screenshots/tests_passed.png)
- **Final documentation:** `Sanjeev_Parajuli_Selenium_Final_Report.pdf` and editable `.docx` (included in the complete submission ZIP)

## Limitations

The suite covers selected Chrome-based functional and UI visibility checks only. It does not include a formal accessibility audit, visual regression, security or performance testing, API automation, mobile responsiveness testing or multiple browsers. Hard-coded inventory expectations may need maintenance if SauceDemo's demonstration data changes.

## License and usage

The project is presented as a training and portfolio automation demonstration. SauceDemo is an external practice application and not owned by the project author.
