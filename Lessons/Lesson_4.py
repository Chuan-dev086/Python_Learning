
# let todo list become an empty array
todo_list = []

# using while true to have a loop that print out the todo list
# let user to input the task in todolist
while True:
    print("Current List:", todo_list)
    user_input = input("Please type the task:")

    # when the input contain "quit" will end the loop
    if user_input == "quit":
        break

    # if user enter remove and task name will remove the task from todolist
    # using strip() will delete the front and back spacing of user input
    elif "remove" in user_input:
        task = user_input.replace("remove", "").strip()
        # check the task isn't inside todolist 
        if task in todo_list:
            todo_list.remove(task)
            print(f"Task deleted: {task}")
        else:
            print(f"Task not found: {task}")

    # if user enter other content will put inside todolist
    else:
        todo_list.append(user_input)




