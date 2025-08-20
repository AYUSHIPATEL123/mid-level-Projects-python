import todolist_cls
obj=todolist_cls.main()            
print("__________Start The Program___________\n")
while True:
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print("select operation : ")
    opt=input("\n1. Enter New Task\n2. Display All Tasks\n3. Done A Task\n4. Delete A Task \nand Q to quit \n selcet the option number : ")
    if opt == '1':
        task=input("Task ?: ")
        obj.add_task(task)
    elif opt == '2':
        obj.show_task()
    elif opt == '3':
        task_no=int(input("Task number that has done: "))
        obj.checked_task(task_no)
        obj.show_task()
    elif opt == '4':
        task_no=int(input("Task number to delete :"))
        obj.del_task(task_no)
    elif opt == 'Q':
        quit()