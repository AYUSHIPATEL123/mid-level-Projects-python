import os
class main():
    
    def __init__(self):
        self.count=1
    
    def add_task(self,task):
        if os.path.getsize('midleveleproj/to-do-list-consbase/tasks.txt') == 0:
            self.count = 1  
        else:
            with open('midleveleproj/to-do-list-consbase/tasks.txt','r',encoding='utf-8') as f:
                lines=f.readlines()
                if not lines:
                    self.count = 1
                else:
                    last_line = lines[-1]
                if '.' in last_line:
                    task_num_str = last_line.split('.')
                    if task_num_str[0].isdigit():
                        self.count = int(task_num_str[0]) + 1
                    else:
                        self.count = 1
                else:
                    self.count = 1
                
        print("______Add Task______")
        with open('midleveleproj/to-do-list-consbase/tasks.txt','a+',encoding='utf-8') as f:
            f.write(f"{self.count}. ❌ {task}\n")
        self.count += 1
    
    def show_task(self):
        with open('midleveleproj/to-do-list-consbase/tasks.txt','r',encoding='utf-8') as f:
            print("_______Tasks To Done_______")
            for line in f.readlines():
                print(line.strip())  
    
    def checked_task(self,check):
        with open('midleveleproj/to-do-list-consbase/tasks.txt','r',encoding='utf-8') as f:
            lines = f.readlines()
            last_line = lines[-1].strip()
            task_num_str = last_line.split('.')
            found=False 
            if check > 0 and check <= int(task_num_str[0]):
                num=0
                for i,line in enumerate(lines):
                    # line=line.strip().split('.')
                    num_str = line.split('.')
                    if num_str[0].isdigit():
                        num = int(num_str[0])
                    if num == check:
                        found=True
                        lines[i] = line.replace('❌','✔️ ')
                        print(f"Task {check} has been marked as Done")
                        break
                if not found:
                    print("Task not found")       
                with open('midleveleproj/to-do-list-consbase/tasks.txt','w',encoding='utf-8') as f:
                    f.writelines(lines)  
            else:
                print("Task number is out of range.")                   
             
    def del_task(self,delete):
        with open('midleveleproj/to-do-list-consbase/tasks.txt','r',encoding='utf-8') as f:
            lines = f.readlines()
            last_line = lines[-1].strip()
            task_num_str = last_line.split('.')
            found=False
            if delete > 0 and delete <= int(task_num_str[0]):
                num=0
                for i,line in enumerate(lines):
                    num_str = line.split('.') 
                    if num_str[0].isdigit():
                        num = int(num_str[0])
                    if num == delete:
                        found=True
                        del lines[i]
                        print(f"Task {delete} has been deleted")
                        break 
                if not found:
                    print("Task not found")   
                with open('midleveleproj/to-do-list-consbase/tasks.txt','w',encoding='utf-8') as f:
                    f.writelines(lines)
            else:
                print("Task number is out of range.")        
                      
         
