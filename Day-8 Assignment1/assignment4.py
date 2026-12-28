## Assignment 4: LLM Response Quality Evaluator
##Objective: Evaluate chatbot response quality using multiple validation functions.

##Python concepts: Functions, lists, dictionaries, conditions, string operations.
##Program: assignment4.py
test_cases = [
    {"id": "TC001", "keywords": ["Goa"], "min_length": 30, "format": "text"},
    {"id": "TC002", "keywords": ["hotel"], "min_length": 30, "format": "text"},
    {"id": "TC003", "keywords": ["Manali"], "min_length": 30, "format": "text"},
    {"id": "TC004", "keywords": ["travel"], "min_length": 30, "format": "text"},
    {"id": "TC005", "keywords": ["budget"], "min_length": 30, "format": "text"},
    {"id": "TC006", "keywords": ["flight"], "min_length": 30, "format": "text"},
    {"id": "TC007", "keywords": ["food"], "min_length": 30, "format": "text"},
    {"id": "TC008", "keywords": ["places"], "min_length": 30, "format": "text"},
    {"id": "TC009", "keywords": ["weather"], "min_length": 30, "format": "text"},
    {"id": "TC010", "keywords": ["trip"], "min_length": 30, "format": "text"}
]

responses = {
    "TC001": "Goa has many beautiful beaches and tourist attractions to visit.",
    "TC002": "Budget hotels provide affordable accommodation and useful facilities.",
    "TC003": "Manali is a popular destination with beautiful mountains and scenery.",
    "TC004": "Travel planning helps organize transportation, accommodation and activities.",
    "TC005": "Budget travel helps reduce expenses during your holiday.",
    "TC006": "Flights can help travelers reach destinations quickly and comfortably.",
    "TC007": "Local food offers different tastes and traditional dishes.",
    "TC008": "Tourist places provide interesting experiences and beautiful views.",
    "TC009": "Weather conditions affect travel plans and outdoor activities.",
    "TC010": "A trip becomes enjoyable with proper planning and preparation."
}


def check_keywords(response, keywords):
    return all(word.lower() in response.lower() for word in keywords)


def check_length(response, min_length):
    return len(response) >= min_length


def check_empty(response):
    return bool(response.strip())


def check_format(response, expected_format):

    if expected_format == "text":
        return isinstance(response, str)

    elif expected_format == "json":
        import json
        try:
            json.loads(response)
            return True
        except json.JSONDecodeError:
            return False

    return False


def evaluate_test(test):

    test_id = test["id"]
    response = responses.get(test_id, "")

    keyword_result = check_keywords(
        response, test["keywords"]
    )

    length_result = check_length(
        response, test["min_length"]
    )

    empty_result = check_empty(response)

    format_result = check_format(
        response, test["format"]
    )

    print("\n" + test_id)

    print("Keyword Validation:",
          "PASS" if keyword_result else "FAIL")

    print("Length Validation:",
          "PASS" if length_result else "FAIL")

    print("Empty Response Check:",
          "PASS" if empty_result else "FAIL")

    print("Format Validation:",
          "PASS" if format_result else "FAIL")

    if all([keyword_result, length_result,
            empty_result, format_result]):
        print("Final Status: PASS")
    else:
        print("Final Status: FAIL")


for test in test_cases:
    evaluate_test(test)