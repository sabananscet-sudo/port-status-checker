# Password Strength Checker

A simple Python program that checks the strength of a password and gives specific advice to make it stronger.

## Features

- Checks whether the password has at least 12 characters.
- Checks for lowercase letters.
- Checks for uppercase letters.
- Checks for digits.
- Checks for special characters.
- Checks against a list of common passwords.
- Detects long runs of the same character.
- Rates the password as **Weak, Medium, or Strong**.
- Gives specific advice for every rule that the password misses.
- Uses `getpass` so the password is not displayed while typing.
- The password is never printed or saved to a file.

## Requirements

- Python 3
- No external libraries are required.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python password_checker.py
```

4. Enter the password when prompted.
5. The password will not be displayed on the screen while typing.

## How the Score Works

The program uses 7 checks. Each successful check gives **1 point**.

| Check | Score |
|---|---:|
| At least 12 characters | +1 |
| Contains lowercase letter | +1 |
| Contains uppercase letter | +1 |
| Contains a digit | +1 |
| Contains a special character | +1 |
| Not a common password | +1 |
| No long run of the same character | +1 |

### Password Rating

| Score | Rating |
|---|---|
| 0–3 | Weak |
| 4–5 | Medium |
| 6–7 | Strong |

## Common Passwords Checked

The program checks against common passwords such as:

- `password`
- `123456`
- `qwerty`
- `12345678`
- `password123`

## Test Results

| # | Test Password | Expected Result | Result |
|---|---|---|---|
| 1 | `password123` | Weak | Weak |
| 2 | `123456` | Weak | Weak |
| 3 | `helloWorld12` | Strong | Strong |
| 4 | `HelloWorld12!` | Strong | Strong |
| 5 | `Aa12345!!!!!!` | Strong | Strong |
| 6 | `Sunset!River9Cloud` | Strong | Strong |

> These are test passwords only and should not be used as real passwords.

## Security Notes

The program uses Python's `getpass` module to hide password input.

The password is:

- Never printed to the screen.
- Never written to a file.
- Never stored in the README.
- Only kept temporarily in memory while the program is running.

## Project Structure

```text
Password-Strength-Checker/
│
├── password_checker.py
└── README.md
```

## Author

Created as part of a Cyber Security Internship Task.