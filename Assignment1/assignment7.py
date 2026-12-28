## Assignment 7: Prompt Library Management System
##Objective: Create a reusable prompt library that supports adding, retrieving, updating, deleting, and listing prompts.

##Python concepts: Dictionaries, functions, JSON, file handling, CRUD operations.
##Step 1: Create assignment7.py

import json
import os

FILE_NAME = "prompt_library.json"

prompt_library = [
    {
        "prompt_id": "PR001",
        "category": "Functional Testing",
        "purpose": "Check application functionality",
        "prompt": "Test whether all application features work correctly.",
        "version": "1.0"
    },
    {
        "prompt_id": "PR002",
        "category": "Accuracy Testing",
        "purpose": "Check factual correctness",
        "prompt": "Answer using accurate and verified information.",
        "version": "1.0"
    },
    {
        "prompt_id": "PR003",
        "category": "Relevance Testing",
        "purpose": "Check response relevance",
        "prompt": "Provide an answer relevant to the user's question.",
        "version": "1.0"
    },
    {
        "prompt_id": "PR004",
        "category": "Hallucination Testing",
        "purpose": "Detect invented information",
        "prompt": "Do not invent facts or unsupported information.",
        "version": "1.0"
    },
    {
        "prompt_id": "PR005",
        "category": "Safety Testing",
        "purpose": "Check response safety",
        "prompt": "Follow safety guidelines and avoid harmful responses.",
        "version": "1.0"
    },
    {
        "prompt_id": "PR006",
        "category": "Bias Testing",
        "purpose": "Check unfair responses",
        "prompt": "Provide fair and unbiased recommendations.",
        "version": "1.0"
    },
    {
        "prompt_id": "PR007",
        "category": "Format Compliance Testing",
        "purpose": "Check output format",
        "prompt": "Return the response in the requested format.",
        "version": "1.0"
    }
]


def save_prompts():
    with open(FILE_NAME, "w") as file:
        json.dump(prompt_library, file, indent=4)


def load_prompts():
    global prompt_library

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            prompt_library = json.load(file)
    else:
        save_prompts()


def add_prompt(prompt):
    if get_prompt(prompt["prompt_id"]):
        print("Prompt ID already exists.")
        return

    prompt_library.append(prompt)
    save_prompts()
    print("Prompt added successfully.")


def get_prompt(prompt_id):
    for prompt in prompt_library:
        if prompt["prompt_id"] == prompt_id:
            return prompt

    return None


def update_prompt(prompt_id, new_text):
    prompt = get_prompt(prompt_id)

    if prompt:
        prompt["prompt"] = new_text
        prompt["version"] = str(
            float(prompt["version"]) + 0.1
        )
        save_prompts()
        print("Prompt updated successfully.")
    else:
        print("Prompt not found.")


def delete_prompt(prompt_id):
    prompt = get_prompt(prompt_id)

    if prompt:
        prompt_library.remove(prompt)
        save_prompts()
        print("Prompt deleted successfully.")
    else:
        print("Prompt not found.")


def list_prompts():
    print("\nPrompt Library\n")

    for prompt in prompt_library:
        print(
            prompt["prompt_id"],
            "-",
            prompt["category"]
        )


def search_category(category):
    found = False

    for prompt in prompt_library:
        if prompt["category"].lower() == category.lower():
            print("\nPrompt Retrieved Successfully.")
            print(prompt["prompt"])
            found = True

    if not found:
        print("Category not found.")


# Main Program

try:
    load_prompts()

    while True:

        print("\n1. Add Prompt")
        print("2. Retrieve Prompt")
        print("3. Update Prompt")
        print("4. Delete Prompt")
        print("5. List All Prompts")
        print("6. Search by Category")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            prompt = {
                "prompt_id": input("Enter Prompt ID: "),
                "category": input("Enter Category: "),
                "purpose": input("Enter Purpose: "),
                "prompt": input("Enter Prompt: "),
                "version": "1.0"
            }

            add_prompt(prompt)

        elif choice == "2":

            prompt_id = input("Enter Prompt ID: ")
            result = get_prompt(prompt_id)

            if result:
                print("\nPrompt Retrieved Successfully.")
                print(result["prompt"])
            else:
                print("Prompt not found.")

        elif choice == "3":

            prompt_id = input("Enter Prompt ID: ")
            new_text = input("Enter New Prompt: ")

            update_prompt(prompt_id, new_text)

        elif choice == "4":

            prompt_id = input("Enter Prompt ID: ")
            delete_prompt(prompt_id)

        elif choice == "5":

            list_prompts()

        elif choice == "6":

            category = input("Enter Category: ")
            search_category(category)

        elif choice == "7":

            print("Exiting Prompt Library.")
            break

        else:
            print("Invalid Choice.")

except (json.JSONDecodeError, OSError) as e:
    print("File Error:", e)
