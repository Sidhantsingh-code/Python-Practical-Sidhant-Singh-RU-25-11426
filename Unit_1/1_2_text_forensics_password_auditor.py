import re
from collections import Counter

def mask_email(text):
    return re.sub(r'([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+)', r'\1***\2', text)

def audit_password(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No spaces": not any(c.isspace() for c in password)
    }
    print("\nPASSWORD AUDIT")
    for rule, passed in rules.items():
        print(("PASS" if passed else "FAIL") + " - " + rule)
    print("Strength score:", sum(rules.values()), "/ 5")

def main():
    paragraph = input("Enter a multi-word paragraph: ").strip()
    password = input("Enter a candidate password: ")
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    categories = {"uppercase":0, "lowercase":0, "digits":0, "special symbols":0, "spaces":0}
    for c in paragraph:
        if c.isupper(): categories["uppercase"] += 1
        elif c.islower(): categories["lowercase"] += 1
        elif c.isdigit(): categories["digits"] += 1
        elif c.isspace(): categories["spaces"] += 1
        else: categories["special symbols"] += 1
    print("\nTEXT FORENSICS REPORT")
    print("Word count:", len(words), "| Sentence count:", len(sentences))
    for key, value in categories.items(): print(key.title()+":", value)
    print("Palindrome words:", [w for w in words if len(w)>1 and w.lower()==w.lower()[::-1]] or "None")
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_email(paragraph))
    audit_password(password)

if __name__ == "__main__": main()
