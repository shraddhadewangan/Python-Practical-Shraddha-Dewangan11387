
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 1
# Question No: 1.2

import re
import string

def password_check(password):
    rules = {
        "Minimum 10 characters": len(password) >= 10,
        "Uppercase letter": any(c.isupper() for c in password),
        "Lowercase letter": any(c.islower() for c in password),
        "Digit": any(c.isdigit() for c in password),
        "Special character": any(c in string.punctuation for c in password),
        "No spaces": not any(c.isspace() for c in password)
    }

    print("\n--- PASSWORD SECURITY REPORT ---")

    score = 0
    for rule, result in rules.items():
        print(rule, ":", "PASS" if result else "FAIL")
        if result:
            score += 1

    print("Password Strength:", score, "/ 6")


def main():
    text = input("Enter a paragraph: ")

    words = re.findall(r"\b\w+\b", text)
    sentences = re.split(r"[.!?]+", text)
    sentences = [s for s in sentences if s.strip()]

    uppercase = sum(c.isupper() for c in text)
    lowercase = sum(c.islower() for c in text)
    digits = sum(c.isdigit() for c in text)
    spaces = sum(c.isspace() for c in text)
    special = sum(
        not c.isalnum() and not c.isspace()
        for c in text
    )

    palindrome = [
        word for word in words
        if len(word) > 1 and word.lower() == word.lower()[::-1]
    ]

    print("\n--- TEXT ANALYSIS REPORT ---")
    print("Total Words:", len(words))
    print("Total Sentences:", len(sentences))
    print("Uppercase Letters:", uppercase)
    print("Lowercase Letters:", lowercase)
    print("Digits:", digits)
    print("Spaces:", spaces)
    print("Special Characters:", special)
    print("Palindrome Words:", palindrome)

    password = input("\nEnter a password: ")
    password_check(password)


if __name__ == "__main__":
    main()
