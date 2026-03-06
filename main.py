from tasks import Task
from utils.storage import load_tasks, save_tasks

def show_menu():
    print("\n=== Gestionnaire de tâches ===")
    print("1. Ajouter une tâche")
    print("2. Lister les tâches")
    print("3. Marquer une tâche comme terminée")
    print("4. Quitter")

def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choix : ")

        if choice == "1":
            title = input("Nom de la tâche : ")
            tasks.append(Task(title))
            save_tasks(tasks)
            print("Tâche ajoutée.")

        elif choice == "2":
            print("\n--- Liste des tâches ---")
            for i, t in enumerate(tasks):
                status = "✔️" if t.done else "❌"
                print(f"{i+1}. {t.title} [{status}]")

        elif choice == "3":
            num = int(input("Numéro de la tâche : ")) - 1
            if 0 <= num < len(tasks):
                tasks[num].mark_done()
                save_tasks(tasks)
                print("Tâche marquée comme terminée.")
            else:
                print("Numéro invalide.")

        elif choice == "4":
            print("Au revoir.")
            break

        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()
