# Design

## Style
Streamlit default theme, wide layout, sidebar menu. High risk red, medium orange, low green, always with the word too.

## Pages
**1. Dashboard**
- Cards: total customers, high-risk customers, open tickets
- Charts: customers by risk level, sentiment by month, tickets by category
- Table: 10 highest-risk customers

**2. Customers**
- Search by ID, pick a customer
- Profile: details, risk % and level, 3 reasons, suggested actions
- History: interactions and complaints, form to add a purchase or call
- Expanders: add customer, edit customer

**3. Tickets**
- Form: customer, complaint text, Save
- Show the detected category, sentiment, priority
- Table: filter by status and category; open first, then high, medium, low
- Close a ticket

**4. Churn Analysis**
- High-risk list
- Bar chart of overall factors
- Model comparison table (numbers from Insharah's notebook)

## Messages
- "Likely to leave: 78% (estimate)"
- "No customer found."
- "Please type the complaint."

## Priority rule
high = negative and billing or technical; medium = other negative; low = the rest.
