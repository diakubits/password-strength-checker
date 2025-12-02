import math
import string

def calculate_entropy(password):
    """Calculate Shannon entropy of the password."""
    if not password:
        return 0
    
    freq = {}
    for char in password:
        freq[char] = freq.get(char, 0) + 1

    entropy = 0 
    lenght = len(password)

    for count in freq.values():
        p = count / lenght
        entropy += -p * math.log2(p)
    
    return entropy * lenght

def evaluate_password(password):
    score = 0
    reasons = []

    if len(password) < 8:
        score -= 20
        reasons.append("Password is too short (minimum 8 characters).")
    else: 
        score += 20

    if any(c.isupper() for c in password):
        score += 20
    else:
        reasons.append("Add at least one uppercase letter.")

    if any(c.islower() for c in password):
        score += 20
    else:
        reasons.append("Add at least one lowercase letter.")

    if any(c.isdigit() for c in password):
        score += 20
    else:
        reasons.append("Add at least one number.")

    symbols = string.punctuation
    if any(c in symbols for c in password):
        score += 20
    else:
        reasons.append("Add at least one special character.")

    entropy = calculate_entropy(password)
    score += min(int(entropy), 20)

    score = max(0, min(score, 100))

    return score, reasons

def main():
    password = input("Enter password to check: ")
    score, reasons = evaluate_password(password)

    print(f"\nPassword Score: {score}/100")

    if reasons:
        print("\nWeaknesses:")
        for r in reasons:
            print(f"- {r}")

    else:
        print("Your password looks strong!")

if __name__ == "__main__":
    main()