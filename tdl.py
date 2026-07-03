todo_list = ["study python", "do homework", "do w3schools exercises", "do free codecamp exercises"]
print("Tasks:", todo_list)
add_task = input("Enter a task to add: ")
todo_list.append(add_task)
print("Updated Tasks:", todo_list)
remove_task = input("Enter a task to remove: ")
if remove_task in todo_list:
    todo_list.remove(remove_task)
    print("Updated Tasks:", todo_list)
else:
    print("task not found")