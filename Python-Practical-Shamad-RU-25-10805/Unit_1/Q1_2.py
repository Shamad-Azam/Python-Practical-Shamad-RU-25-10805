
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 1
# Question No: 1.2
# Program: Text Forensics & Password Policy Auditor

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()

sentence_count = (
    paragraph.count(".") +
    paragraph.count("!") +
    paragraph.count("?")
)

print("\n========== TEXT ANALYSIS REPORT ==========")

print("Total Words:", len(words))
print("Total Sentences:", sentence_count)
print("Total Characters:", len(paragraph))


uppercase = 0
lowercase = 0
digits = 0
special_symbols = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special_symbols += 1

print("\n--- Character Breakdown ---")
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special_symbols)
print("Spaces:", spaces)

palindrome_words = []

for word in words:
    clean_word = word.strip(".,!?;:'\"()[]{}")
    if clean_word.isalpha():
        if clean_word.lower() == clean_word[::-1].lower():
            palindrome_words.append(clean_word)

print("\n--- Palindrome Words ---")
print(palindrome_words)

# 4. Reverse Every Word Using Slicing
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print("\n--- Reversed Words ---")
print(" ".join(reversed_words))

# 5. Masked Preview (Email and Phone Number)
def mask_preview(text):
    masked_words = []

    for word in text.split():
        clean_word = word.rstrip(".,!?;:")
        ending = word[len(clean_word):]

        # Mask email address
        if "@" in clean_word:
            parts = clean_word.split("@", 1)
            local = parts[0]
            domain = parts[1]

            if local:
                masked = local[:1] + "*" * max(1, len(local) - 1)
                masked += "@" + domain
            else:
                masked = "*" + "@" + domain

        # Mask phone number
        elif sum(ch.isdigit() for ch in clean_word) >= 7:
            remaining = 4
            result = []

            for ch in reversed(clean_word):
                if ch.isdigit():
                    if remaining > 0:
                        result.append(ch)
                        remaining -= 1
                    else:
                        result.append("*")
                else:
                    result.append(ch)

            masked = "".join(reversed(result))

        else:
            masked = clean_word

        masked_words.append(masked + ending)

    return " ".join(masked_words)


print("\n--- Masked Preview ---")
print(mask_preview(paragraph))

# 6. Password Security Evaluation
score = 0

print("\n========== PASSWORD SECURITY REPORT ==========")

# Rule 1: Minimum length of 10
if len(password) >= 10:
    print("1. Minimum 10 Characters: PASS")
    score += 1
else:
    print("1. Minimum 10 Characters: FAIL")

# Rule 2: Mixed uppercase and lowercase
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("2. Mixed Case: PASS")
    score += 1
else:
    print("2. Mixed Case: FAIL")

# Rule 3: At least one digit
if any(ch.isdigit() for ch in password):
    print("3. Contains Digit: PASS")
    score += 1
else:
    print("3. Contains Digit: FAIL")

# Rule 4: At least one special symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("4. Contains Special Symbol: PASS")
    score += 1
else:
    print("4. Contains Special Symbol: FAIL")

# Rule 5: No spaces
if not any(ch.isspace() for ch in password):
    print("5. No Spaces: PASS")
    score += 1
else:
    print("5. No Spaces: FAIL")

# Final Password Strength
print("\nPassword Strength Score:", score, "/5")

if score == 5:
    print("Password Strength: STRONG")
elif score >= 3:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: WEAK")

print("\n========== PROGRAM COMPLETED ==========")
print("Thank you for using the Text Forensics & Password Policy Auditor!")
print("Developed by: Md Abdush Shamad Azam (RU-25-10805)")
