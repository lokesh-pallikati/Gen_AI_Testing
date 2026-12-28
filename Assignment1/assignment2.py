## Assignment 2: Automated Test Case Execution Engine
##Objective: Create reusable Python functions to execute multiple chatbot test cases.

##Python concepts: Functions, parameters, return statements, loops.
##Program: assignment2.py
test_cases = [
    {"id": "TC001", "keyword": "order", "response": "Your order is confirmed."},
    {"id": "TC002", "keyword": "refund", "response": "Your payment is successful."},
    {"id": "TC003", "keyword": "return", "response": "You can return the product."},
    {"id": "TC004", "keyword": "payment", "response": "Payment completed successfully."},
    {"id": "TC005", "keyword": "delivery", "response": "Your delivery is on the way."},
    {"id": "TC006", "keyword": "available", "response": "Product is available."},
    {"id": "TC007", "keyword": "cancel", "response": "Your order can be cancelled."},
    {"id": "TC008", "keyword": "exchange", "response": "Exchange is available."},
    {"id": "TC009", "keyword": "discount", "response": "No offers are available."},
    {"id": "TC010", "keyword": "support", "response": "Contact customer support."}
]

def execute_test_case(test_id, actual_response, expected_keyword):

    if expected_keyword.lower() in actual_response.lower():
        return "PASS"

    return "FAIL"


def execute_all_tests():

    passed = 0
    failed = 0

    for test in test_cases:

        result = execute_test_case(
            test["id"],
            test["response"],
            test["keyword"]
        )

        print(test["id"], "-", result)

        if result == "PASS":
            passed += 1
        else:
            failed += 1

    total = len(test_cases)
    percentage = (passed / total) * 100

    print("\nTotal Tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print("Pass Percentage: {:.2f}%".format(percentage))


execute_all_tests()