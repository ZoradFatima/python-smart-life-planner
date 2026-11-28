<p align="center"><img src="assets/banner.svg" alt="Smart Life Planner banner" width="100%"></p>

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Open%20Preview-16a34a?style=for-the-badge&logo=githubpages&logoColor=white)](https://ZoradFatima.github.io/python-smart-life-planner/preview.html)

# Smart Life Planner – Pakistan Trip Planner & Monthly Budget Manager

## 1. Project Overview

Smart Life Planner is a Python 3.10+ command-line application with two connected practical modules: estimate a Pakistan trip from destination data and manage a monthly household or personal budget. Cost figures are illustrative estimates stored in `data/destinations.json`; they are not guaranteed market prices. The application uses a 10% emergency allowance on trip subtotal.

| Module | Main file | Topic |
|---|---|---|
| Pakistan Trip Planner | `services/trip_planner.py` | Trip cost, feasibility, itinerary and alternatives |
| Monthly Budget Manager | `services/budget_manager.py` | Planned categories, actual expenses, savings and overspending |
| PDF Reports | `pdf/pdf_generator.py` | Confirmed trip and budget report generation |

![Task overview](assets/overview.svg)

## 2. Folder Structure

```text
python-smart-life-planner/
├── main.py
├── config/developer.json
├── models/                 # Destination, Expense, TripPlan, Budget
├── services/               # Planner, calculations, budget and reports
├── utils/                  # Validation, calculations, JSON persistence
├── pdf/                    # ReportLab PDF generation
├── data/                   # Destination estimates and saved records
├── reports/                 # Generated PDFs (not committed)
├── tests/                   # Pytest suite
├── assets/                  # Self-contained SVG diagrams and PNG previews
├── requirements.txt
├── .gitignore
└── README.md
```

## 3. Pakistan Trip Planner

### Summary and rules
- Collect budget, travellers, destination, departure city, days, nights, travel category, transport and accommodation.
- Transportation = per-person fare × travellers.
- Rooms = ceiling(travellers ÷ room capacity); accommodation = room rate × rooms × nights.
- Food = per-person/day × travellers × days; activities and miscellaneous are per traveller.
- Emergency reserve = 10% of subtotal. Zero nights means zero accommodation.
- Status distinguishes Within Budget, Exactly Within Budget and Over Budget.
- Alternatives are recalculated from destination data; only candidate plans at or below budget are returned as feasible.

![Trip planner flow](assets/trip_flow.svg)

### Code Methods Description

| Method | Purpose |
|---|---|
| `TripPlanner.build()` | Validates trip inputs and creates a calculated plan |
| `TripCostCalculator.calculate()` | Calculates transport, rooms, lodging, food and reserve |
| `TripFeasibilityChecker.check()` | Classifies the budget boundary |
| `TripPlanner.alternatives()` | Tests reduced travellers/duration and destinations |
| `TripPlanner.modify()` | Builds a separate draft; original remains unchanged |

### Input Validation
Budget must be positive; travellers and days are bounded positive integers; nights may be zero but cannot exceed days. Unknown destinations, missing departure city and unsupported preferences are rejected with a clear `ValueError`.

### Expected Results
The program prints a total, per-person cost, feasibility, any shortage, suggested feasible alternatives and a day-wise itinerary. Confirmed plans are saved to `data/trips.json`; PDF generation is offered only after confirmation.

## 4. Monthly Budget Manager

### Summary and rules
- Create a monthly budget with Home & Kitchen or Personal Finance type.
- Add categories and planned allocations; categories can be custom.
- Add, update and delete actual expense records by unique ID.
- Calculate planned/actual totals, balance, savings, savings percentage, category overspending and unallocated funds.

![Monthly budget flow](assets/budget_flow.svg)

### Code Methods Description

| Method | Purpose |
|---|---|
| `MonthlyBudgetManager.create()` | Validates and creates a monthly budget |
| `add_category()` / `set_planned()` | Creates or changes category allocations |
| `add_expense()` | Validates and stores an actual expense |
| `update_expense()` / `delete_expense()` | Maintains expense records by ID |
| `summary()` | Uses category aggregation to calculate financial totals |

### Input Validation
Amounts cannot be negative. Category names are required and duplicate categories or expense IDs are rejected. Missing expense IDs cannot be updated or deleted.

### Expected Results
The summary includes total planned and actual spending, remaining balance, savings and savings percentage, category-wise overspending, overall overspending and unallocated funds. Budget records are saved as JSON after the user chooses the save/confirm option.

## 5. UML Diagram

A **class diagram** was selected because the application models destinations, trip plans, budgets, expenses and service classes with separate responsibilities.

![UML class diagram](assets/uml_diagram.svg)

## 6. Concepts and Techniques Used

- Variables, numeric/string types, conditions and loops.
- Functions, reusable calculations, formatting and input validation.
- Lists, dictionaries, sets/tuples in data processing; comprehensions for filtering and sorting.
- JSON file handling and exception handling.
- OOP: classes, objects, attributes, methods and dataclasses.
- `Counter`, `defaultdict` and `deque` from `collections` for category counts, grouping and recent activity.
- Pytest parametrization, fixtures, temporary directories and assertions.

## 7. How to Run

### Requirements
Python 3.10 or newer. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Clone using your own GitHub username after publishing:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/python-smart-life-planner.git
cd python-smart-life-planner
```

Run the application:

```bash
python main.py
# alternatives on systems where these commands are configured:
python3 main.py
py main.py
```

Before public submission, edit `config/developer.json` with your name, actual GitHub username and a publishable email. Never put private credentials there.

## 8. Sample Execution

Example calculation using the supplied Murree estimate (2 travellers, 2 days, 1 night, Guest House, Bus):

```text
Transportation: PKR 5,000.00
Accommodation:  PKR 6,500.00
Food:          PKR 7,200.00
Activities:    PKR 2,400.00
Miscellaneous: PKR 1,200.00
Emergency (10%): PKR 2,230.00
Total:         PKR 24,530.00
```

Example validation failure:

```text
Could not create trip: Nights cannot be greater than days.
```

The values above are calculated from the bundled sample data, not live quotations.

## 9. Test Cases

Run:

```bash
python -m pytest -q
```

| # | Scenario | Inputs | Expected result |
|---|---|---|---|
| 1 | Exact budget boundary | Cost 100, budget 100 | Exactly Within Budget |
| 2 | PKR 1 over | Cost 101, budget 100 | Over Budget; shortage 1 |
| 3 | Zero-night trip | 3 travellers, 2 days, 0 nights | Accommodation 0 |
| 4 | Room capacity | 5 travellers, capacity 4 | 2 rooms |
| 5 | Unknown destination | Atlantis | ValueError |
| 6 | Duplicate expense | Reuse expense ID | ValueError |
| 7 | Missing JSON | Path does not exist | Default empty records |
| 8 | Unconfirmed PDF | Confirm false | PDF generation rejected |

The test suite checks calculation and service behavior, not just menu rendering. Execute the tests in your own environment to see the local test summary; do not treat an unrun test count as a verified result.

## 10. PDF Reports

Install `reportlab` using `requirements.txt`. After confirming a trip or monthly budget, choose the PDF option. Reports are written to `reports/` with unique names. Every page includes a page number and developer footer. PDFs are generated from the current calculated data; they are not pre-generated sample reports.

## 11. Assumptions

- Destination fares and rates are demonstration estimates and can be edited in the JSON file.
- The emergency allowance is 10% of transport, accommodation, food, activities and miscellaneous subtotal.
- Activities and miscellaneous costs are per traveller per trip; food is per traveller per day.
- The itinerary is a practical generated outline, not a live booking or route schedule.
- For a cancelled change, the draft is discarded; only confirmed plans are marked and saved.

## 12. Author

**Author:** Zorad Fatima
