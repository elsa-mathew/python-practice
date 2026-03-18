from utils.logger import log

task_list = []

def add_task(title):
    if title.strip() == "":
        log("Task Title cannot be empty")
        return
    task={
            "title" : title , 
            "completed" : False
         }

    task_list.append(task)

    log("Task successfully added")

def view_tasks():
    if not task_list:
        log("No relevant task....add task...!!")
        return

    else:
        for index,task in enumerate(task_list):
            if not task["completed"]:
                status="Task Not Done Yet"
            else:
                status="Task done "
            log(f"{index+1} . {task["title"]} , [{status}]")

def mark_task_complete(index):
    if not task_list:
        log("No task available")
        return
    
    try:
        if not index.strip():
            log("Enter a valid position ")
            return

        index=int(index)
        task = task_list[index-1]
        task["completed"]= True

        log("status updated successfully")     
    
    except:
        log(" Please enter a valid position")

def delete_task(index):
    if not task_list:
        log("No task available")
        return
    try:
        if not index.strip():
            log("Enter a valid position ")
            return

        index=int(index)
    
        task_list.remove(task_list[index-1])

        log("Task successfully removed...!")

    except:
        log(" Please enter a valid position")       