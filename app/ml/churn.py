def predict(customer):
    return 0.78, ["Short contract raises the risk",
                  "High monthly charges raise the risk",
                  "No tech support raises the risk"]

def overall_factors():
    return {"Contract": 0.40, "Tenure": 0.30, "Monthly charges": 0.20}
