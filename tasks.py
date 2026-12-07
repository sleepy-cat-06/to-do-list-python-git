def show_tasks(tasks):
    if not tasks:
        print("Danh sach cong viec dang trong .")
        return 
    print("\nDanh sach cong viec:")
    for index, task in enumerate(tasks,start=1):
        print(f"{index}.{tasks}")
def add_task(tasks,title):
    if title.strip():
        tasks.append(title.strip())
        print(f"Da them:{title.strip()}")

def remove_task(tasks,index):
    if 1<=index<=len(tasks):
        removed=tasks.pop(index-1)
        print(f"Da xoa:{removed}")
    else:
        print("So thu tu khong hop le.")
