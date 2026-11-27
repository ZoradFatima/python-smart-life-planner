
from pathlib import Path
from datetime import datetime
from uuid import uuid4
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from utils.calculations import money
class PDFReportGenerator:
    def __init__(self, developer_config="config/developer.json", reports_dir="reports"):
        import json
        self.config_path=Path(developer_config); self.reports_dir=Path(reports_dir)
        try: self.developer=json.loads(self.config_path.read_text(encoding="utf-8"))
        except (OSError,ValueError): self.developer={"developer_name":"Developer","github_username":"not-configured","email":"not-configured"}
    def _footer(self,canvas,doc):
        canvas.saveState(); canvas.setFont("Helvetica",8)
        name=self.developer.get("developer_name","Developer"); user=self.developer.get("github_username","not-configured"); email=self.developer.get("email","not-configured")
        canvas.drawString(15*mm,10*mm,f"{name} | GitHub: {user} | Email: {email}")
        canvas.drawRightString(195*mm,10*mm,f"Page {doc.page}")
        canvas.restoreState()
    def _save(self,story,prefix):
        self.reports_dir.mkdir(parents=True,exist_ok=True)
        path=self.reports_dir/f"{prefix}_{datetime.now():%Y%m%d_%H%M%S}_{uuid4().hex[:8]}.pdf"
        doc=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=15*mm,leftMargin=15*mm,topMargin=16*mm,bottomMargin=18*mm)
        doc.build(story,onFirstPage=self._footer,onLaterPages=self._footer)
        return path
    def trip(self,plan,confirmed=False):
        if not confirmed or not plan.confirmed: raise ValueError("Confirm the trip plan before generating its PDF.")
        styles=getSampleStyleSheet(); story=[Paragraph("Smart Life Planner",styles["Title"]),Paragraph("Pakistan Trip Plan",styles["Heading1"]),Spacer(1,5)]
        story.append(Paragraph(f"Report ID: {uuid4().hex[:12]} | Generated: {datetime.now():%Y-%m-%d %H:%M}",styles["Normal"]))
        details=[["Destination",plan.destination],["Departure city",plan.departure_city],["Travellers",str(plan.travellers)],["Duration",f"{plan.days} days / {plan.nights} nights"],["Travel",plan.transportation],["Accommodation",plan.accommodation]]
        story.append(Table(details,colWidths=[45*mm,120*mm],style=TableStyle([("GRID",(0,0),(-1,-1),.4,colors.grey),("BACKGROUND",(0,0),(0,-1),colors.whitesmoke),("PADDING",(0,0),(-1,-1),6)])))
        rows=[["Expense","Estimated amount"]]+[[k.title(),money(v)] for k,v in plan.costs.items() if k!="rooms"]+[["Rooms",str(plan.costs["rooms"])],["Total",money(plan.total)],["Per person",money(plan.per_person)],["Budget",money(plan.budget)],["Balance / shortage",money(plan.budget-plan.total)],["Status",plan.status]]
        story += [Spacer(1,8),Table(rows,colWidths=[80*mm,85*mm],style=TableStyle([("GRID",(0,0),(-1,-1),.4,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.lightblue),("PADDING",(0,0),(-1,-1),5)])),Paragraph("Day-wise itinerary",styles["Heading2"])]
        for item in plan.itinerary: story.append(Paragraph(f"Day {item['day']}: {item['activity']}",styles["BodyText"]))
        return self._save(story,"trip")
    def budget(self,budget,manager,confirmed=False):
        if not confirmed: raise ValueError("Confirm the monthly budget before generating its PDF.")
        styles=getSampleStyleSheet(); summary=manager.summary(budget)
        story=[Paragraph("Smart Life Planner",styles["Title"]),Paragraph("Monthly Financial Report",styles["Heading1"]),Paragraph(f"Month: {budget.month} | Type: {budget.budget_type} | Report ID: {uuid4().hex[:12]}",styles["Normal"]),Paragraph(f"Available: {money(budget.available)}",styles["Normal"]),Spacer(1,8)]
        totals=summary["category_totals"]; rows=[["Category","Planned","Actual","Difference"]]
        for c,p in budget.planned.items(): rows.append([c,money(p),money(totals.get(c,0)),money(p-totals.get(c,0))])
        rows += [["TOTAL",money(summary["planned"]),money(summary["actual"]),money(summary["planned"]-summary["actual"])]]
        story.append(Table(rows,colWidths=[55*mm,38*mm,38*mm,38*mm],style=TableStyle([("GRID",(0,0),(-1,-1),.4,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.lightblue),("PADDING",(0,0),(-1,-1),5)])))
        for label,key in [("Remaining balance","remaining"),("Savings","savings"),("Savings percentage","savings_percentage"),("Overall overspending","overall_overspending"),("Unallocated amount","unallocated")]:
            story.append(Paragraph(f"{label}: {summary[key]}{'%' if key=='savings_percentage' else ''}",styles["Normal"]))
        return self._save(story,"budget")
