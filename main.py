from tasks import add_task, remove_task, show_tasks


def main():
    tasks = []
    print("=== QUAN LY CONG VIEC ===")
    while True:
        print("\n1. Xem | 2. Them | 3. Xoa | 4. Thoat")
        choice = input("Chon chuc nang: ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks, input("Nhap cong viec: "))
        elif choice == "3":
            show_tasks(tasks)
            idx = input("Nhap so thu tu can xoa: ").strip()
            if idx.isdigit():
                remove_task(tasks, int(idx))
        elif choice == "4":
            break


if __name__ == "__main__":
    main()