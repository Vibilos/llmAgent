from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(len(result))
print(f"last 50 chars: {result[-50:]}")

print("--- main.py ---")
print(get_file_content("calculator", "main.py"))
print("")

print("--- calculator ---")
print(get_file_content("calculator", "pkg/calculator.py"))
print("")

print("--- cat ---")
print(get_file_content("calculator", "/bin/cat"))
print("")

print("--- does_not_exist.py ---")
print(get_file_content("calculator", "pkg/does_not_exist.py"))