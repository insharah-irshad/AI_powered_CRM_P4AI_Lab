# Aiman: complaints, NLP and database

**Your files:** `data/tickets.csv`, `app/ml/tickets.py`, `app/ml/actions.py`, `app/services.py`, `load_data.py`

## Wed
- [ ] Push `services.py` returning sample values (function list in architecture.md) so Ashweena can use it
- [ ] Collect 200 complaints, 50 each: billing, technical, service, general
- [ ] Category model (TF-IDF with Logistic Regression)
- [ ] Sentiment with the pretrained Hugging Face model `cardiffnlp/twitter-roberta-base-sentiment-latest`

## Thu
- [ ] Priority rule (design.md)
- [ ] Suggested actions: call high-risk customers; fix open billing or technical issues; offer a discount if high risk with no tickets
- [ ] Create the SQLite tables (architecture.md)

## Fri
- [ ] Load customers and tickets; replace sample values with database queries

## Sat and Sun
- [ ] Test accuracy, write the data and NLP sections; rehearse
