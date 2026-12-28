## Assignment 5: Automated Test Execution with Exception Handling
##Objective: Execute multiple test cases while handling errors without stopping the entire program.

##Python concepts: Try-except, KeyError, TypeError, dictionaries, lists, JSON.
##Program: assignment5.py
import json

test_cases = [
    {"id": "TC001", "expected_keyword": "order", "response": "Your order is confirmed."},
    {"id": "TC002", "expected_keyword": "refund", "response": "Payment completed."},
    {"id": "TC003", "response": "Your product is delivered."},
    {"id": "TC004", "expected_keyword": "return", "response": "Return is available."},
    {"id": "TC005", "expected_keyword": "payment", "response": "Payment successful."},
    {"id": "TC006", "expected_keyword": "delivery", "response": "Delivery is scheduled."},
    {"id": "TC007", "expected_keyword": "cancel", "response": "Order cancelled."},
    {"id": "TC008", "expected_keyword": "support", "response": "Contact support."},
    {"id": "TC009", "expected_keyword": "discount", "response": "Discount is available."},
    {"id": "TC010", "expected_keyword": "exchange", "response": "Exchange is available."},
    {"id": "TC011", "expected_keyword": "available", "response": "Product available."},
    {"id": "TC012", "expected_keyword": "shipped", "response": "Order shipped."},
    {"id": "TC013", "expected_keyword": "refund", "response": None},
    {"id": "TC014", "expected_keyword": "warranty", "response": "Warranty provided."},
    {"id": "TC015", "expected_keyword": "order", "response": "Order confirmed."},
    {"id": "TC016", "expected_keyword": "payment", "response": "Payment failed."},
    {"id": "TC017", "expected_keyword": "product", "response": "Product available."},
    {"id": "TC018", "expected_keyword": "delivery", "response": "Delivery completed."},
    {"id": "TC019", "expected_keyword": "return", "response": "Return accepted."},
    {"id": "TC020", "expected_keyword": "refund", "response": "Refund processed."}
]

passed = 0
failed = 0
errors = []

for test in test_cases:

    test_id = test.get("id", "UNKNOWN")

    try:
        keyword = test["expected_keyword"]
        response = test["response"]

        if not isinstance(response, str):
            raise TypeError("Response must be a string")

        if keyword.lower() in response.lower():
            print(test_id, "- PASS")
            passed += 1
        else:
            print(test_id, "- FAIL")
            failed += 1

    except KeyError as e:
        print(test_id, "- ERROR: Missing", e)

        errors.append({
            "test_id": test_id,
            "error": "Missing field " + str(e)
        })

    except TypeError as e:
        print(test_id, "- ERROR:", e)

        errors.append({
            "test_id": test_id,
            "error": str(e)
        })

    except Exception as e:
        print(test_id, "- ERROR:", e)

        errors.append({
            "test_id": test_id,
            "error": str(e)
        })

total = len(test_cases)

print("\nExecution Completed")
print("\nTotal:", total)
print("Passed:", passed)
print("Failed:", failed)
print("Errors:", len(errors))

with open("execution_errors.json", "w") as file:
    json.dump(errors, file, indent=4)

print("\nErrors saved to execution_errors.json")
