# Import the random module to shuffle the given
# list of student names at the beginning.
import random


#Function 1: Generate new groups
def generate_groups(first_round, round_num):
    """
    Generate a new round of grouping.
    The first round of grouping has been generated randomly.
    Each student in the first round can be accessed using nested loops and the modulo operator.
    Return a nested list containing five groups of four students.
    
    """    
    
    groups = []

    for i in range(5):
        group = []

        for j in range(4):

            #The new row index
            #Shift each colum by a different number of rows.
            #Use modulo 5 to circulate the row index between 0 and 4
            new_row = (i + j * (round_num - 1)) % 5

            student = first_round[new_row][j]
            #Add selected students to the group
            group.append(student)
            
        # Add the completed group to the list of groups
        groups.append(group)

    return groups

#Function 2: display the grouping results
def print_groups(groups, round_num):
    """
    Display the current round of grouping,
    including the round number, group numbers, and students' names in each group.
    
    """
    print("Round", round_num, "grouping is:")
    
    for i in range(5):
        print("Group", i + 1, ":", groups[i])


def main():
    """
    Organize the group generation program.

    First, get the input of student names.
    Second, generate the first round of grouping randomly.
    Then ask users whether they want to continue or end the program.
    If they want to continue, generate additional rounds of grouping, up to five rounds in total.
    Print the results in the shell.

    """    
    
#Part 1: Input student names and check how many names are there
    while True:
        name = input("Enter 20 names of students:")
        student_name = name.split(", ")
        list_length = len(student_name)
        if list_length != 20:
            print("There are not 20 names! Try again!")
        else:
            print("There are 20 names! Correct!")
            break
        
    #Part 2: Generate the first round randomly
    random.shuffle(student_name)
    first_round = [student_name[i:i+4] for i in range(0, 20, 4)]
    print_groups(first_round, 1)


    #Part 3: Ask the user whether they want to continue.
    # Generate additional rounds if they input "y" for yes

    count = 1
    #Stop generating new gouping when users input "n" for no, or there are already 5 rounds of grouping.
    while True:
        answer = input("Continue? (y/n): ")

        if answer.lower() == "n":
            print("Program ended.")
            break
        
        elif answer.lower() == "y":
            if count < 5:
                count += 1
                new_groups = generate_groups(first_round, count)
                print_groups(new_groups, count)
                
            else:
                print("Error! There is no new grouping!")
                break

if __name__ == "__main__":
    main()         
        
