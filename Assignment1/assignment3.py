## Assignment 3: JSON-Based Test Case Management
##Objective: Store test cases separately in JSON, execute them, and save results in another JSON file.

##Python concepts: JSON, file handling, loops, exception handling.
##Program:Create assignment3.py
import json

responses = {
    "TC001": "You can return a damaged product.",
    "TC002": "Your refund will be processed.",
    "TC003": "Track your order using the order ID.",
    "TC004": "We accept different payment methods.",
    "TC005": "The product is available.",
    "TC006": "Your delivery is expected soon.",
    "TC007": "You can cancel your order.",
    "TC008": "You can exchange the product.",
    "TC009": "Contact customer support.",
    "TC010": "A discount is available.",
    "TC011": "Your order is confirmed.",
    "TC012": "Your order has been shipped.",
    "TC013": "Your refund will be credited.",
    "TC014": "The product includes a warranty.",
    "TC015": "Please check your payment details."
}

try:
    with open("test_cases.json", "r") as file:
        test_cases = json.load(file)

    print("Test cases loaded successfully:", len(test_cases))

    for test in test_cases:

        test_id = test["test_id"]
        keyword = test["expected_keyword"]
        response = responses.get(test_id, "")

        if keyword.lower() in response.lower():
            test["status"] = "PASS"
        else:
            test["status"] = "FAIL"

    with open("test_results.json", "w") as file:
        json.dump(test_cases, file, indent=4)

    print("Test execution completed.")
    print("\nResults saved to test_results.json")

except FileNotFoundError:
    print("Error: test_cases.json file not found.")

except json.JSONDecodeError:
    print("Error: Invalid JSON format.")

except KeyError as e:
    print("Missing field:", e)

except Exception as e:
    print("Unexpected Error:", e)