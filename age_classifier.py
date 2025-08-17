# Age Group Classifier Program
# This program repeatedly asks the user for their age
# validates the input, and tells them their age group.
# The user can choose to enter more ages or exit.

print("Age Group Classifier Program")

# Begin the loop control variable
keep_going = "yes"

# Loop as long as the user wants to continue
while keep_going.lower() == "yes":
    # Prompt user to enter their age
    age_input = input("Enter your age: ")
    
    # Validate input: must be all digits and greater than 0
    while not age_input.isdigit() or int(age_input) <= 0:
        print("Please enter a valid positive number for age.")
        age_input = input("Enter your age: ")
    
    # Convert valid input to an integer
    age = int(age_input)

    # Determine and display the age group
    if age < 6:
        print("You are too young for elementary school.")
    elif age <= 10:
        print("You are in Primary or Elementary School.")
    elif age <= 13:
        print("You are in Middle School.")
    elif age <= 18:
        print("You are in High School.")
    else:
        print("You are an adult. Choose your career path.")

    # Ask user if they want to enter another age
    keep_going = input("Would you like to enter another age? (yes/no): ")

# Exit message after user chooses not to continue
print("Thank you for using the Age Group Classifier. Goodbye!")
