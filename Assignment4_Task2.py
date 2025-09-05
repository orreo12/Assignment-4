# Step 1: Take user input and write it to output.txt
user_input = input("Enter text to write to the file: ")
with open('output.txt', 'w') as file:
    file.write(user_input + '\n')

# Step 2: Append additional data to the same file
additional_data = input("Enter additional text to append: ")
with open('output.txt', 'a') as file:
    file.write(additional_data + '\n')

# Step 3: Read and display the final content of the file
with open('output.txt', 'r') as file:
    print("Final content of output.txt:")
    for line in file:
        print(line, end='')
