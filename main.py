with open("Input/Names/invited_names.txt" , "r") as names:
    name_list = [line.strip() for line in names]

for name in name_list:
    with open("Input/Letters/starting_letter.txt" , "r") as letter:
        content = letter.read()
        print(content)
        personalized_letter = content.replace("[name]", name)

    with open(f"Output/ReadyToSend.{name}_letter.txt" , "w") as final_letter:
        final_letter.write(personalized_letter)
