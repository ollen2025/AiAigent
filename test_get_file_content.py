from functions.get_file_content import get_file_content

content1 = get_file_content("calculator", "lorem.txt")
print(f'Length: {len(content1)}')
print(f'{content1[-100:]}')
Opgave_1 = get_file_content("calculator", "main.py")
Opgave_2 = get_file_content("calculator", "pkg/calculator.py")
Opgave_3 = get_file_content("calculator", "/bin/cat")
Opgave_4 = get_file_content("calculator", "pkg/does_not_exist.py")

print("Result for main.py:")
print(f'Length: {len(Opgave_1)}')
print(f'{Opgave_1}')

print("Result for pkg/calculator.py:")
print(f'Length: {len(Opgave_2)}')
print(f'{Opgave_2}')

print("Result for /bin/cat:")
print(f'Length: {len(Opgave_3)}')
print(f'{Opgave_3}')

print("Result for pkg/does_not_exist.py:")
print(f'Length: {len(Opgave_4)}')
print(f'{Opgave_4}')