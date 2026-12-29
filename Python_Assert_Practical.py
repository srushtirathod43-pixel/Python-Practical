# Python Practical: Understanding the assert Keyword
# Aim: To understand the assert keyword in Python and apply assertions
#      in various scenarios.

# Task 1: Modify check_positive_number() to assert that the number
# is neither None nor 0 before performing any other checks.

def check_positive_number(number):
    assert number is not None, "Number must not be None."
    assert number != 0, "Number must not be zero."

    if number > 0:
        return "The number is positive."
    return "The number is negative."


# Task 2: Write an assertion to validate that a string contains
# only alphanumeric characters.

def validate_alphanumeric(text):
    assert isinstance(text, str), "Input must be a string."
    assert text.isalnum(), "String must contain only letters and numbers."
    return "The string is alphanumeric."


# Task 3: Add an assertion to check that a dictionary contains
# a specific key-value pair before proceeding with its operations.

def validate_dictionary(data, required_key, required_value):
    assert isinstance(data, dict), "Input must be a dictionary."
    assert required_key in data and data[required_key] == required_value, (
        "The required key-value pair is missing or does not match."
    )
    return "The required key-value pair is present."


# Task 4: Create an assertion to verify that a list of dictionaries
# has consistent key names across all dictionaries.

def validate_consistent_keys(records):
    assert isinstance(records, list), "Input must be a list."

    if not records:
        return "The list is empty; there are no dictionaries to compare."

    assert all(isinstance(item, dict) for item in records), (
        "Every item in the list must be a dictionary."
    )

    expected_keys = set(records[0].keys())
    assert all(set(item.keys()) == expected_keys for item in records), (
        "All dictionaries must contain the same key names."
    )
    return "All dictionaries have consistent key names."


# Demonstration of all four tasks.
# Change the values below to try different test cases.

if __name__ == "__main__":
    print("Task 1:", check_positive_number(10))
    print("Task 2:", validate_alphanumeric("Python123"))
    print(
        "Task 3:",
        validate_dictionary(
            {"name": "Asha", "age": 20},
            "name",
            "Asha"
        )
    )
    print(
        "Task 4:",
        validate_consistent_keys([
            {"name": "Asha", "age": 20},
            {"name": "Riya", "age": 21}
        ])
    )
