import csv
import json
from pathlib import Path


LOW_LIMIT_THRESHOLD = 50000
YOUNG_AGE_THRESHOLD = 25
HIGH_BILL_THRESHOLD = 10000
LOW_PAYMENT_THRESHOLD = 2000

LOW_LIMIT_POINTS = 20
YOUNG_AGE_POINTS = 10
LATE_PAYMENT_POINTS = 30
HIGH_BILL_LOW_PAYMENT_POINTS = 25
DEFAULT_POINTS = 40

HIGH_RISK_THRESHOLD = 70
MEDIUM_RISK_THRESHOLD = 30


class CustomerRiskScorer:
    def calculate_risk_score(self, limit_bal, age, pay_0, bill_amt1, pay_amt1, default_next_month):
        risk_score = 0

        if limit_bal < LOW_LIMIT_THRESHOLD:
            risk_score += LOW_LIMIT_POINTS

        if age < YOUNG_AGE_THRESHOLD:
            risk_score += YOUNG_AGE_POINTS

        if pay_0 >= 1:
            risk_score += LATE_PAYMENT_POINTS

        if bill_amt1 > HIGH_BILL_THRESHOLD and pay_amt1 < LOW_PAYMENT_THRESHOLD:
            risk_score += HIGH_BILL_LOW_PAYMENT_POINTS

        if default_next_month == 1:
            risk_score += DEFAULT_POINTS

        return risk_score

    def determine_risk_level(self, risk_score):
        if risk_score >= HIGH_RISK_THRESHOLD:
            risk_level = "High"
        elif risk_score >= MEDIUM_RISK_THRESHOLD:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        return risk_level

    def recommend_action(self, risk_level):
        if risk_level == "High":
            return "Call customer immediately"
        elif risk_level == "Medium":
            return "Send reminder notification"
        else:
            return "No urgent action"

    def build_prompt(
        self,
        customer_id,
        limit_bal,
        age,
        pay_0,
        bill_amt1,
        pay_amt1,
        default_next_month,
        risk_score,
        risk_level,
        recommended_action
    ):
        prompt = (
            "Customer " + str(customer_id) + " has a " + risk_level + " default risk "
            + "with a risk score of " + str(risk_score) + ".\n\n"
            + "Customer profile:\n"
            + "- Credit limit: " + str(limit_bal) + "\n"
            + "- Age: " + str(age) + "\n"
            + "- Latest payment status PAY_0: " + str(pay_0) + "\n"
            + "- Latest bill amount: " + str(bill_amt1) + "\n"
            + "- Latest payment amount: " + str(pay_amt1) + "\n"
            + "- Default next month: " + str(default_next_month) + "\n\n"
            + "Recommended action: " + recommended_action + ".\n\n"
            + "Write a short, professional explanation for a banking customer representative."
        )

        return prompt


data_path = Path("data/UCI_Credit_Card.csv")
text_output_path = Path("outputs/risk_results.txt")
json_output_path = Path("outputs/risk_results.json")
prompt_output_path = Path("outputs/banking_prompts.json")

scorer = CustomerRiskScorer()

with open(data_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    count = 0
    result_lines = []
    result_records = []
    prompt_records = []

    for row in reader:
        try:
            customer_id = int(row["ID"])
            limit_bal = int(row["LIMIT_BAL"])
            age = int(row["AGE"])
            pay_0 = int(row["PAY_0"])
            bill_amt1 = int(row["BILL_AMT1"])
            pay_amt1 = int(row["PAY_AMT1"])
            default_next_month = int(row["default.payment.next.month"])
        except ValueError:
            print("Bozuk veri bulundu, bu müşteri atlandı.")
            continue

        risk_score = scorer.calculate_risk_score(
            limit_bal,
            age,
            pay_0,
            bill_amt1,
            pay_amt1,
            default_next_month
        )

        risk_level = scorer.determine_risk_level(risk_score)
        recommended_action = scorer.recommend_action(risk_level)

        prompt = scorer.build_prompt(
            customer_id,
            limit_bal,
            age,
            pay_0,
            bill_amt1,
            pay_amt1,
            default_next_month,
            risk_score,
            risk_level,
            recommended_action
        )

        result_line = (
            "Customer ID: " + str(customer_id)
            + " | Score: " + str(risk_score)
            + " | Level: " + risk_level
            + " | Action: " + recommended_action
        )

        print(result_line)
        result_lines.append(result_line)

        result_record = {
            "customer_id": customer_id,
            "limit_bal": limit_bal,
            "age": age,
            "pay_0": pay_0,
            "bill_amt1": bill_amt1,
            "pay_amt1": pay_amt1,
            "default_next_month": default_next_month,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "recommended_action": recommended_action
        }

        prompt_record = {
            "customer_id": customer_id,
            "prompt": prompt
        }

        result_records.append(result_record)
        prompt_records.append(prompt_record)

        count += 1

        if count == 5:
            break

with open(text_output_path, "w", encoding="utf-8") as output_file:
    for line in result_lines:
        output_file.write(line + "\n")

with open(json_output_path, "w", encoding="utf-8") as json_file:
    json.dump(result_records, json_file, ensure_ascii=False, indent=4)

with open(prompt_output_path, "w", encoding="utf-8") as prompt_file:
    json.dump(prompt_records, prompt_file, ensure_ascii=False, indent=4)

print("TXT sonucu outputs/risk_results.txt dosyasına kaydedildi.")
print("JSON sonucu outputs/risk_results.json dosyasına kaydedildi.")
print("Prompt sonucu outputs/banking_prompts.json dosyasına kaydedildi.")