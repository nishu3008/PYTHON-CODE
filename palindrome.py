import re

def is_palindrome(s: str) -> bool:
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]

def main():
    s = input("Enter a string: ")
    if is_palindrome(s):
        print("✅ It's a palindrome!")
    else:
        print("❌ Not a palindrome!")

if __name__ == "__main__":
    main()
