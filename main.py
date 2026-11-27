
import json
from pathlib import Path
from services.trip_planner import TripPlanner
from services.budget_manager import MonthlyBudgetManager
from utils.data_manager import DataManager
from utils.calculations import money
from pdf.pdf_generator import PDFReportGenerator
BASE=Path(__file__).parent
def input_num(prompt):
    return input(prompt).strip()
def trip_menu(planner,trip_store):
    try:
        dests=planner.destinations()
        print("Destinations:",", ".join(d.name for d in dests))
        budget=float(input_num("Budget PKR: ")); people=int(input_num("Travellers: "))
        destination=input_num("Destination: "); departure=input_num("Departure city: ")
        days=int(input_num("Days: ")); nights=int(input_num("Nights: "))
        transport=input_num("Transport (Bus/Car/Train/Flight): ") or "Bus"
        accommodation=input_num("Accommodation (Guest House/Hotel): ") or "Guest House"
        plan=planner.build(budget,people,destination,departure,days,nights,transport=transport,accommodation=accommodation)
        print(f"Estimated total: {money(plan.total)} | {plan.status} | Per person: {money(plan.per_person)}")
        if plan.total>budget:
            print("Shortage:",money(plan.total-budget))
            for alt in planner.alternatives(plan): print("Alternative:",alt["kind"],alt.get("destination",alt.get("travellers",alt.get("days",""))))
        for item in plan.itinerary: print(f"Day {item['day']}: {item['activity']}")
        if input_num("Confirm plan and save? (y/n): ").lower()=="y":
            plan.confirmed=True; saved=trip_store.load([]); saved.append(plan.to_dict()); trip_store.save(saved)
            print("Saved. Generate PDF? (y/n)")
            if input_num("> ").lower()=="y": print("PDF:",PDFReportGenerator().trip(plan,confirmed=True))
        else: print("Plan not saved.")
    except (ValueError, OSError, KeyError) as exc: print("Could not create trip:",exc)
def budget_menu(manager,budget_store):
    try:
        month=input_num("Budget month (YYYY-MM): "); kind=input_num("Type (Home & Kitchen/Personal Finance): ")
        available=float(input_num("Monthly available PKR: ")); budget=manager.create(month,kind,available)
        starter=manager.HOME if kind=="Home & Kitchen" else manager.PERSONAL
        for category in starter:
            amount=input_num(f"Planned for {category} (blank=0): ") or "0"
            manager.add_category(budget,category,float(amount))
        while True:
            print("1 Add expense  2 Summary  3 Confirm/save/PDF  4 Return")
            choice=input_num("> ")
            if choice=="1":
                manager.add_expense(budget,input_num("Expense ID: "),input_num("Category: "),input_num("Description: "),float(input_num("Amount: ")),input_num("Date YYYY-MM-DD: "))
            elif choice=="2":
                print(json.dumps(manager.summary(budget),indent=2,default=dict))
            elif choice=="3":
                budget_store.save(budget_store.load([])+[budget.to_dict()])
                print("Budget saved. Generate PDF? (y/n)")
                if input_num("> ").lower()=="y": print("PDF:",PDFReportGenerator().budget(budget,manager,confirmed=True))
                break
            elif choice=="4": break
            else: print("Invalid menu option.")
    except (ValueError,OSError) as exc: print("Budget error:",exc)
def main():
    planner=TripPlanner(BASE/"data/destinations.json"); manager=MonthlyBudgetManager()
    trips=DataManager(BASE/"data/trips.json"); budgets=DataManager(BASE/"data/budgets.json")
    while True:
        print("\nSMART LIFE PLANNER\n1. Pakistan Trip Planner\n2. Monthly Budget Manager\n3. View Previous Reports\n4. Developer Information\n5. Exit")
        choice=input_num("Select: ")
        if choice=="1": trip_menu(planner,trips)
        elif choice=="2": budget_menu(manager,budgets)
        elif choice=="3":
            print("Saved trips:",len(trips.load([])),"| Saved budgets:",len(budgets.load([])))
            report_dir=BASE/"reports"; print("PDF reports:",", ".join(p.name for p in report_dir.glob("*.pdf")) or "None")
        elif choice=="4":
            try: print((BASE/"config/developer.json").read_text(encoding="utf-8"))
            except OSError: print("Developer configuration is missing.")
        elif choice=="5": print("Goodbye!"); break
        else: print("Invalid menu option. Choose 1–5.")
if __name__=="__main__": main()
