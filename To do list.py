tasks = []

def print_welcome():
    print("\n🌟 Welcome to Your Awesome To-Do List! 🌟")
    print("Get ready to crush your tasks and stay super organized! 🚀\n")

def show_menu():
    print("\n📋 What's next on your list?")
    print("1️⃣ View all my tasks")
    print("2️⃣ Add a new task")
    print("3️⃣ Mark a task as completed")
    print("4️⃣ Delete a task")
    print("5️⃣ Show my progress")
    print("6️⃣ Exit the app")

def view_tasks():
    if not tasks:
        print("🎉 You're all clear! No tasks yet—add one to get started!")
    else:
        print("\n📝 Your Tasks:")
        for i, task in enumerate(tasks, 1):
            status = "✅ Done!" if task["done"] else "⏳ Not Done"
            priority = f" (Priority: {task['priority']})" if task.get('priority') else ""
            due_date = f" (Due: {task['due_date']})" if task.get('due_date') else ""
            print(f"{i}. {task['name']} — {status}{priority}{due_date}")

def add_task():
    task_name = input("✍ What's the new task? ").strip()
    if not task_name:
        print("😅 Oops, tasks can't be empty. Try again!")
        return
    
    priority = input("🌟 Set priority (High/Medium/Low, or press Enter to skip): ").strip().capitalize()
    if priority not in ["High", "Medium", "Low"]:
        priority = "Medium"  # Default if invalid or skipped
    
    due_date = input("📅 Set a due date (e.g., 2025-08-10, or press Enter to skip): ").strip()
    if not due_date:
        due_date = None
    
    tasks.append({"name": task_name, "done": False, "priority": priority, "due_date": due_date})
    print(f"🎉 Added '{task_name}' to your list! Let's do this! 💪")

def mark_task_done():
    if not tasks:
        print("😎 No tasks to mark yet—add some first!")
        return
    
    view_tasks()
    try:
        num = int(input("✅ Which task did you conquer? Enter the number: "))
        if 1 <= num <= len(tasks):
            if tasks[num - 1]["done"]:
                print(f"🙌 '{tasks[num - 1]['name']}' is already done! Pick another.")
            else:
                tasks[num - 1]["done"] = True
                print(f"🥳 Woo-hoo! '{tasks[num - 1]['name']}' is now marked as completed!")
        else:
            print("😕 That number doesn't match any task. Try again!")
    except ValueError:
        print("🤔 Please enter a valid number.")

def delete_task():
    if not tasks:
        print("🤷‍♂ No tasks to delete—your list is empty!")
        return
    
    view_tasks()
    try:
        num = int(input("🗑 Which task do you want to remove? Enter the number: "))
        if 1 <= num <= len(tasks):
            confirm = input(f"⚠ Are you sure you want to delete '{tasks[num - 1]['name']}'? (y/n): ").lower()
            if confirm == 'y':
                removed = tasks.pop(num - 1)
                print(f"🗑 '{removed['name']}' has been removed. Poof! ✨")
            else:
                print("😊 No worries, task kept safe!")
        else:
            print("😕 That number doesn't match any task. Try again!")
    except ValueError:
        print("🤔 Please enter a valid number.")

def show_progress():
    if not tasks:
        print("📊 No tasks yet, so you're at 0% complete. Add some tasks to track your progress!")
        return
    
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["done"])
    completion_rate = (completed_tasks / total_tasks) * 100
    
    print("\n📈 Your Task Progress:")
    print(f"✅ Completed: {completed_tasks}/{total_tasks} tasks")
    print(f"🌟 Completion Rate: {completion_rate:.1f}%")
    if completion_rate == 100:
        print("🎉 Amazing job! You've completed all your tasks! 🏆")
    elif completion_rate > 50:
        print("💪 You're killing it! More than half done—keep going!")
    else:
        print("🚀 You're on your way! Tackle a few more tasks to boost your progress!")

def run_todo_app():
    print_welcome()
    while True:
        show_menu()
        choice = input("\n👉 Pick an option (1-6): ").strip()
        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            mark_task_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            show_progress()
        elif choice == "6":
            print("\n👋 Thanks for using the To-Do List! You're awesome—keep shining! 🌟")
            break
        else:
            print("😅 Oops, please pick a number between 1 and 6.")

if _name_ == "_main_":
    run_todo_app()