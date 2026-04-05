#The below python code demonstrates the use of lists, live chnages to lists, loops and user input for a an interactivity




todo_list = []

while True:
  

  if not todo_list:
    print("Your ToDo list is empty")

  else:
    index = 1
    for task in todo_list:
      print(f"{index}. {task}")
      index += 1

  print("Options: ")
  print("1) Add Task")
  print("2) Remove Task")
  print("3) Quit")

  choice = input()

  if choice == "1":
    print("Adding Task")
    new_task = input()
    todo_list.append(new_task)
    print(f"Your new task: {new_task} has been added to your ToDo list")

  elif choice == "2":
    print("First, lets check if your ToDo list is empty...")
    
    
    if not todo_list:
      print("Your ToDo List is empty")

    
    else:
      print(todo_list.pop())
      print("Ok, your last task has now been removed")


  elif choice == "3":
    print("Quitting")
    break
