# Task 1

try:
    with open('sample.txt', 'r') as file:
        for line in file:
            print(line, end='')  # end='' avoids adding extra newlines
except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")

# file1 = open('sample.txt', 'r')
# # statements()
# reading_file = file1.read()
# print(reading_file)
# file1.close()

