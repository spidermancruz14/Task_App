# task_app.py

import tkinter as tk

# 2. Definir la clase TaskManager (Modelo del Comportamiento)
class TaskManager:
    # Atributo: tasks (lista)
    def __init__(self):
        self.tasks = []

    # Método para agregar tareas
    def add_task(self, task):
        if task.strip() != "":
            self.tasks.append(task)

    # Método para devolver la lista de tareas
    def get_tasks(self):
        return self.tasks

# 4. Implementar la clase TaskApp que maneje la GUI
class TaskApp:
    # i. Recibir una instancia de TaskManager
    def __init__(self, root, manager):
        self.manager = manager
        root.title("Task Manager")

        # ii. Crear los widgets
        self.entry = tk.Entry(root, width=48)
        self.entry.pack(pady=5)

        self.button = tk.Button(root, text="Add Task", command=self.add_task)
        self.button.pack(pady=5)

        self.listbox = tk.Listbox(root, width=50)
        self.listbox.pack(pady=5)

    def add_task(self):
        task = self.entry.get()
        self.manager.add_task(task)
        self.entry.delete(0, tk.END)
        self.update_list()

    # iii. Actualizar la lista
    def update_list(self):
        self.listbox.delete(0, tk.END)
        for t in self.manager.get_tasks():
            self.listbox.insert(tk.END, t)

# 5. Código para ejecutar la app
if __name__ == "__main__":
    root = tk.Tk()
    manager = TaskManager()
    app = TaskApp(root, manager)
    root.mainloop()