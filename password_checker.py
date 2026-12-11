import string
import getpass

COMMON_PASSWORDS = {
    "password",
    "123456",
    "qwerty",
    "12345678",
    "password123",
}


def check_password(password):
    score = 0
    advice = []

    if len(password) >= 12:
        score += 1
    else:
        advice.append("Use at least 12 characters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        advice.append("Add at least one lowercase letter.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        advice.append("Add at least one uppercase letter.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        advice.append("Add at least one digit.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        advice.append("Add at least one special character.")

    if password.lower() in COMMON_PASSWORDS:
        advice.append(
            "Avoid common passwords such as password, 123456, or qwerty."
        )
    else:
        score += 1

    if any(
        password[i] == password[i + 1] == password[i + 2]
        == password[i + 3] == password[i + 4] == password[i + 5]
        for i in range(len(password) - 5)
    ):
        advice.append("Avoid long runs of the same character.")
    else:
        score += 1

    if score <= 3:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, advice


password = getpass.getpass("Enter your password: ")

strength, advice = check_password(password)

print(f"Password Strength: {strength}")

if advice:
    print("Advice:")
    for item in advice:
        print(f"- {item}")
else:
    print("Great! Your password meets all the strength requirements.")