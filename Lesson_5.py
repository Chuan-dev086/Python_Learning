import json


# the function to read the data(if have file)
def load_tasks():
    try:
        # open a file name todo.json , "r" means (read)
        with open("todo.json", "r") as file:
            return json.load(
                file
            )  # json.load convert the json inside file become Python list
        # if file not found, will return an empty array
    except FileNotFoundError:
        return []


# function that save the data when every changes is make
def save_tasks(todo_list):
    # "w" means (write)
    with open("todo.json", "w") as file:
        # json.dump convert the python list data into json format ,
        #  indent=4 put 4 indentation make the formattion prettier
        json.dump(todo_list, file, indent=4)


# the function of opening
def say_hello():
    print("Hello")
    print("Welcome to my app !!!")


# show the list function
def show_current_list(todo_list):
    #  \n means change row will space one row to make page more tidy
    print("\n--- Current List ---")
    # if todolist is empty will print empty
    # len() will calculate the element inside the list
    if len(todo_list) == 0:
        print("(Empty)")
    else:
        # to show the data with it's index
        # enumerate will give index and task inside todolist
        # it will display the data with index+1 because the index starts with 0
        for index, task in enumerate(todo_list):
            # f"" is f-string that allow us put the variables and expression(+ - * /) inside curly bracket {}
            print(f"{index + 1}.{task}")
    print("------------------------")


#  run the app function
def run_todo_app():
    # load the data into todolist
    todo_list = load_tasks()

    # while True will run the loop until it face break or other interupt
    # strip() will cut the spacing in front or at back
    while True:
        show_current_list(todo_list)
        user_input = input("Please type the task (or 'quit' to 'exit'): ").strip()

        # if user enter "quit" the loop will ended
        # the break will stop the while loop not close the interpretor
        if user_input == "quit":
            print("Goodbye!")
            break
        # delete tasks
        # if user enter the tasks opening with remove it will seperate the words between remove and others and the task_to_remove will replace with the words after remove
        # it will check the task available if not ,will print out error
        # if have task , will delete it and save the current task
        # if user don't type remove will update the list and save
        # .append() will add the element to the last of the list
        elif user_input.startswith("remove "):
            task_to_remove = user_input.replace("remove ", "").strip()
            if task_to_remove in todo_list:
                todo_list.remove(task_to_remove)
                save_tasks(todo_list)
            else:
                print(f"Error: {task_to_remove} not found.")
        else:
            todo_list.append(user_input)
            save_tasks(todo_list)


say_hello()
run_todo_app()
