"""Simple rules that suggest what the owner should do."""

def suggest_actions(score, tickets):   # tickets: list of dicts
    high_risk = score >= 0.6
    open_tickets = [t for t in tickets if t.get("status") == "open"]
    urgent = {t["category"] for t in open_tickets} & {"billing", "technical"}
    result = []
    if high_risk:
        result.append("Call the customer")
    for category in sorted(urgent):
        result.append(f"Fix the open {category} issue")
    if high_risk and not tickets:
        result.append("Offer a discount")
    if not result:
        result.append("Reply to the open complaint" if open_tickets
                      else "No action needed right now")
    return result
