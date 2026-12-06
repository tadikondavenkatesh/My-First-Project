from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def calculate_emi(principal, annual_rate, tenure_months):
    monthly_rate = annual_rate / (12 * 100)
    if monthly_rate == 0:
        return principal / tenure_months
    factor = (1 + monthly_rate) ** tenure_months
    return principal * monthly_rate * factor / (factor - 1)

def build_schedule(principal, annual_rate, tenure_months, emi):
    monthly_rate = annual_rate / (12 * 100)
    balance = principal
    rows = []
    total_interest = 0.0

    for month in range(1, tenure_months + 1):
        interest = balance * monthly_rate
        principal_paid = emi - interest

        # Correct the final instalment for rounding / residual balance.
        if month == tenure_months or principal_paid > balance:
            principal_paid = balance
            payment = principal_paid + interest
        else:
            payment = emi

        balance = max(0.0, balance - principal_paid)
        total_interest += interest
        rows.append({
            "month": month,
            "payment": round(payment, 2),
            "principal": round(principal_paid, 2),
            "interest": round(interest, 2),
            "balance": round(balance, 2)
        })
        if balance <= 0:
            break

    return rows, total_interest

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json(silent=True) or {}
    try:
        principal = float(data.get("principal", 0))
        annual_rate = float(data.get("rate", 0))
        tenure_value = float(data.get("tenure", 0))
        tenure_unit = data.get("unit", "years")

        if tenure_unit not in ("years", "months"):
            raise ValueError("Choose years or months.")
        if principal <= 0:
            raise ValueError("Loan amount must be greater than zero.")
        if annual_rate < 0 or annual_rate > 100:
            raise ValueError("Interest rate must be between 0 and 100.")
        if tenure_value <= 0:
            raise ValueError("Loan tenure must be greater than zero.")

        months = round(tenure_value * 12) if tenure_unit == "years" else round(tenure_value)
        if months < 1 or months > 600:
            raise ValueError("Tenure must be between 1 and 600 months.")

        emi = calculate_emi(principal, annual_rate, months)
        schedule, total_interest = build_schedule(principal, annual_rate, months, emi)
        total_payment = sum(row["payment"] for row in schedule)

        return jsonify({
            "emi": round(emi, 2),
            "principal": round(principal, 2),
            "total_interest": round(total_interest, 2),
            "total_payment": round(total_payment, 2),
            "months": months,
            "schedule": schedule
        })
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc) or "Please enter valid numbers."}), 400

if __name__ == "__main__":
    app.run(debug=True)
