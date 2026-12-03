from tools import calculator

valid = [
    "125 * 48",
    "250 + 750",
    "144 / 12",
    "(10 + 5) * 3",
    "2 ** 10",
    "-5 + 20",
    "7 // 2",
    "17 % 5",
    "1,000 * 3",
    "3 × 4",
]

invalid = [
    "10 / 0",
    "abc",
    "2 +",
    "",
    "__import__('os').system('ls')",
    "open('.env').read()",
    "9 ** 99999",
    "[1, 2, 3]",
]

print("=== VALID ===")
for e in valid:
    print(f"{e!r:20} -> {calculator.invoke({'expression': e})}")

print("\n=== INVALID ===")
for e in invalid:
    print(f"{e!r:35} -> {calculator.invoke({'expression': e})}")