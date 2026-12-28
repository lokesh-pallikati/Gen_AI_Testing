## Activity 5: GenAI Testing – Python Practical Assignments
##This activity contains 7 Python assignments, covering chatbot response validation, test automation, JSON management, LLM response evaluation, exception handling, Gemini API integration, and prompt library management.

##Python concepts: Lists, dictionaries, loops, conditions, counters.
##Program: assignment1.py

test_cases = [
    {"id": "TC001", "question": "How can I return a product?", "expected_keyword": "return"},
    {"id": "TC002", "question": "When will my refund arrive?", "expected_keyword": "refund"},
    {"id": "TC003", "question": "How can I track my order?", "expected_keyword": "delivery"},
    {"id": "TC004", "question": "What payment methods are accepted?", "expected_keyword": "payment"},
    {"id": "TC005", "question": "Is the laptop available?", "expected_keyword": "available"},
    {"id": "TC006", "question": "How long does delivery take?", "expected_keyword": "delivery"},
    {"id": "TC007", "question": "Can I cancel my order?", "expected_keyword": "cancel"},
    {"id": "TC008", "question": "How do I get a refund?", "expected_keyword": "refund"},
    {"id": "TC009", "question": "Can I exchange a product?", "expected_keyword": "exchange"},
    {"id": "TC010", "question": "Why did my payment fail?", "expected_keyword": "payment"}
]

responses = {
    "TC001": "You can return a product within the return period.",
    "TC002": "Your refund will be processed soon.",
    "TC003": "Your order is out for delivery.",
    "TC004": "We accept multiple payment methods.",
    "TC005": "The laptop is currently available.",
    "TC006": "Delivery usually takes 3 to 5 days.",
    "TC007": "You can cancel your order before shipping.",
    "TC008": "Your refund will be initiated soon.",
    "TC009": "You can exchange an eligible product.",
    "TC010": "Please check your payment details."
}

passed = 0
failed = 0

for test in test_cases:
    test_id = test["id"]
    keyword = test["expected_keyword"]
    response = responses.get(test_id, "")

    if keyword.lower() in response.lower():
        print(test_id, "- PASS")
        passed += 1
    else:
        print(test_id, "- FAIL")
        failed += 1

print("\nTotal Test Cases:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)