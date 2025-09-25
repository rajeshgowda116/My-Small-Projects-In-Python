task=[]
def show_menu():
  print("\nT-DO LIST APP")
  print("1.View Task")
  print('2.Add task')
  print('3.Remove task')
  print('4.Exit')
def viwe_task():
  if len(task)==0:
    print('No tasks yet! add something')
  else:
    print('Your tasks')
    for i, tasks in enumerate(task):
      print(f"{i+1}.{tasks}")
def add_task():
  tasks=input('Enter your task \n')
  task.append(tasks)
  print('Your Task Is Added')
def remove_task():
  viwe_task()
  if len(task)>0:
    try:
      task_num=int(input('Enter task number to remove'))
      removed=task.pop(task_num-1)
      print(f'Task {removed} removed')
    except(ValueError,IndexError):
      print('invalid task number')
while True:
  show_menu()
  choise=int(input('choose one option\n'))
  if choise ==1:
    viwe_task()
  elif choise==2:
    add_task()
  elif choise==3:
    remove_task()
  elif choise==4:
    print('Exiting.......goodbye')
    break
  else:
    print('invalid choise try again')


