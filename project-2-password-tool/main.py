"""Password generation and basic password-strength estimation."""

from __future__ import annotations

import re
import secrets
import string
from dataclasses import dataclass


CHARACTER_GROUPS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{}:,.?",
}
COMMON_PASSWORDS = {"password", "password123", "123456", "qwerty", "admin", "letmein"}


@dataclass(frozen=True)
class StrengthResult:
    rating: str
    score: int
    suggestions: tuple[str, ...]


def generate_password(length: int, groups: list[str] | None = None) -> str:
    """Generate a password containing at least one character from every selected group."""
    selected = list(CHARACTER_GROUPS) if groups is None else groups
    if length < 1:
        raise ValueError("Password length must be at least 1.")
    if not selected or any(group not in CHARACTER_GROUPS for group in selected):
        raise ValueError("Select at least one valid character group.")
    if length < len(selected):
        raise ValueError(f"Length must be at least {len(selected)} for the selected groups.")

    required = [secrets.choice(CHARACTER_GROUPS[group]) for group in selected]
    alphabet = "".join(CHARACTER_GROUPS[group] for group in selected)
    password = required + [secrets.choice(alphabet) for _ in range(length - len(required))]
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def check_strength(password: str) -> StrengthResult:
    """Return a transparent heuristic rating; this is not a breach database check."""
    if not password:
        return StrengthResult("Weak", 0, ("Use a non-empty password.",))

    score = 0
    suggestions: list[str] = []
    groups = [
        (r"[a-z]", "lowercase letters"),
        (r"[A-Z]", "uppercase letters"),
        (r"\d", "numbers"),
        (r"[^A-Za-z0-9]", "special characters"),
    ]
    score += min(len(password) // 4, 4)
    if len(password) < 12:
        suggestions.append("Use at least 12 characters.")
    for pattern, label in groups:
        if re.search(pattern, password):
            score += 1
        else:
            suggestions.append(f"Add {label}.")
    lowered = password.casefold()
    if lowered in COMMON_PASSWORDS:
        score = 0
        suggestions.append("Avoid common passwords.")
    if re.search(r"(.)\1{2,}", password):
        score = max(score - 1, 0)
        suggestions.append("Avoid repeating the same character many times.")
    if score >= 7:
        rating = "Strong"
    elif score >= 4:
        rating = "Medium"
    else:
        rating = "Weak"
    return StrengthResult(rating, score, tuple(dict.fromkeys(suggestions)))


def ask_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Enter y or n.")


def run() -> None:
    while True:
        print("\n=== Password Generator & Strength Checker ===")
        print("1. Generate a password\n2. Check password strength\n3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            try:
                length = int(input("Password length: ").strip())
                groups = [
                    name for name in CHARACTER_GROUPS
                    if ask_yes_no(f"Include {name}? (y/n): ")
                ]
                print("Generated password:", generate_password(length, groups))
            except ValueError as error:
                print("Error:", error)
        elif choice == "2":
            result = check_strength(input("Password to check: "))
            print(f"Strength: {result.rating} (score {result.score})")
            for suggestion in result.suggestions:
                print("-", suggestion)
        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Choose an option from 1 to 3.")


if __name__ == "__main__":
    run()
