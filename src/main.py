from services.task_service import add_task , view_tasks , mark_task_complete , delete_task
from utils.logger import log

def menu():
    while True:

        print("\nTASK MANAGER SYSTEM")
        print("\n1.Add Task")
        print("2.View Tasks")
        print("3.Mark Task Complete")
        print("4.Delete Task")
        print("5.Exit")
        print("\n")
        option=int(input("Enter any option( 1-5 ) : "))

        if option==1:
            title=input("Add task name : ")
            add_task(title)

        elif option==2:
            view_tasks()

        elif option==3:
            position=input("Enter the index value : ")
            mark_task_complete(position)

        elif option==4:
            position=input("Enter the index value : ")
            delete_task(position)

        elif option==5:
            log("Exiting from the system...!")
            break

        else:
            log("Invalid Option....Select from 1 to 5")
        
menu()

