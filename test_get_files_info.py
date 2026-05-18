from functions.get_files_info import get_files_info

Opgave_1 = get_files_info("calculator", ".")
Opgave_2 = get_files_info("calculator", "pkg")
Opgave_3 = get_files_info("calculator", "/bin")
Opgave_4 = get_files_info("calculator", "../")

print("Result for current directory:")
print(Opgave_1)
print("Result for 'pkg' directory:")
print(Opgave_2)
print("Result for '/bin' directory:")
print(Opgave_3)
print("Result for '../' directory:")
print(Opgave_4)