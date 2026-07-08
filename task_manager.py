def show_menu():
    print("\nGerenciador de Tarefas!")
    print("Menu:")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Marcar tarefa como concluída")
    print("4. Editar tarefa")
    print("5. Apagar tarefa")
    print("6. Listar tarefas pendentes")
    print("7. Listar tarefas concluídas")
    print("8. Sair do programa")

def get_task_index(tasks, message):
    try:
        index = int(input(message))
    except ValueError:
        print("\nDigite um valor válido")
        return None

    real_index = index - 1

    if real_index < 0 or real_index >= len(tasks):
        print("\nTarefa inválida!")
        return None

    return real_index

def get_task_info():
    print("\nDigite as informações da tarefa...")

    task_title = input("\nDigite o título da tarefa: ").strip()

    while not task_title:
        print("\nO título da tarefa é obrigatório!")
        task_title = input("Digite o título da tarefa: ").strip()
    
    description = input("\nDigite uma breve descrição: ").strip()
    print("\nPrioridade: (B)baixa - (M)média - (A)alta")
    priority = input("Qual nível de prioridade: ").strip().upper()

    while priority not in ["A", "B", "M"]:
        print("\nPrioridade inválida. Use B, M ou A.")
        priority = input("Qual nível de prioridade: ").strip().upper()

    return task_title, description, priority

def add_task(tasks, task_title, description, priority):
    task = {"title": task_title,
            "description": description,
            "priority": priority,
            "completed": False
            }
    
    tasks.append(task)

def format_priority(priority):
    if priority == "A":
        return "Alta"
    
    if priority == "M":
        return "Média"
    
    if priority == "B":
        return "Baixa"
    
    else:
        return "Prioridade inválida!"

def show_tasks(tasks):
    print("\nLista de tarefas...")

    if not tasks:
        print("\nNenhuma tarefa registrada!")
        return

    for index, task in enumerate(tasks, start=1):
        if task["completed"] == True:
            completed = "✓"
        else:
            completed = " "
        
        print(f"{index}. "
              f"Tarefa: {task['title']} | "
              f"Descrição: {task['description']} | "
              f"Prioridade: {format_priority(task['priority'])} | "
              f"Concluída [{completed}]")

def complete_task(tasks):
    if not tasks:
        print("\nNenhuma tarefa registrada!")
        return
    
    show_tasks(tasks)

    real_index = get_task_index(tasks, "\nSelecione a tarefa que deseja concluir: ")

    if real_index is None:
        return
    
    task = tasks[real_index]

    if task["completed"] == True:
        print("Tarefa já concluída!")
    else:
        task["completed"] = True
        print("Tarefa marcada como concluída!")

def edit_task(tasks):
    if not tasks:
        print("\nNenhuma tarefa registrada!")
        return
    
    show_tasks(tasks)

    real_index = get_task_index(tasks, "\nSelecione a tarefa que deseja editar: ")

    if real_index is None:
        return
    
    task = tasks[real_index]

    print("\nDigite os novos dados da tarefa, deixe em branco para manter o dado atual.")

    new_title = input(f"\nDigite o novo título da tarefa ({task['title']}): ").strip()
    new_description = input(f"\nDigite a nova descrição ({task['description']}): ").strip()
    new_priority = input(f"\nNova prioridade ({format_priority(task['priority'])}) | (B) baixa - (M) média - (A) alta: ").strip().upper()

    while new_priority and new_priority not in ["A", "B", "M"]:
        print("\nPrioridade inválida. Use B, M ou A.")
        new_priority = input(f"\nNova prioridade ({task['priority']}): ").strip().upper()

    if new_title:
        task["title"] = new_title
    
    if new_description:
        task["description"] = new_description
    
    if new_priority:
        task["priority"] = new_priority

    print("\nTarefa atualizada com sucesso!")

def delete_task(tasks):
    if not tasks:
        print("\nNenhuma tarefa registrada!")
        return
    
    show_tasks(tasks)

    real_index = get_task_index(tasks, "\nSelecione a tarefa que deseja excluir: ")

    if real_index is None:
        return

    removed_task = tasks.pop(real_index)
    print(f"\nA tarefa ({removed_task['title']}) foi excluída com sucesso!")

def show_pending_tasks(tasks):
    print("\nLista de tarefas pendentes...")

    if not tasks:
        print("\nNenhuma tarefa registrada!")
        return
    
    pending_task = False

    for index, task in enumerate(tasks, start=1):
        if task["completed"] == False:
            pending_task = True

            print(f"{index}. "
                  f"Tarefa: {task['title']} | "
                  f"Descrição: {task['description']} | "
                  f"Prioridade: {format_priority(task['priority'])}"
                  )
            
    if pending_task == False:
        print("\nNenhuma tarefa pendente!")

def show_completed_tasks(tasks):
    print("\nLista de tarefas concluídas...")

    if not tasks:
        print("\nNenhuma tarefa registrada!")
        return
    
    completed_task = False

    for index, task in enumerate(tasks, start=1):
        if task["completed"] == True:
            completed_task = True

            print(f"{index}. "
                  f"Tarefa: {task['title']} | "
                  f"Descrição: {task['description']} | "
                  f"Prioridade: {format_priority(task['priority'])}"
                  )
            
    if completed_task == False:
        print("\nNenhuma tarefa concluída!")

tasks = []

while True:
    show_menu()
    option = input("Escolha uma das opções acima: ").strip()

    if option == "1":
        task_title, description, priority = get_task_info()
        add_task(tasks, task_title, description, priority)
        print("Tarefa adicionada com sucesso!")

    elif option == "2":
        show_tasks(tasks)

    elif option == "3":
        complete_task(tasks)

    elif option == "4":
        edit_task(tasks)

    elif option == "5":
        delete_task(tasks)

    elif option == "6":
        show_pending_tasks(tasks)

    elif option == "7":
        show_completed_tasks(tasks)

    elif option == "8":
        print("Programa finalizado. Até logo!")
        break

    else:
        print("Opção inválida!")