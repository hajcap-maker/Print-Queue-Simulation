import tkinter as tk
from tkinter import ttk, messagebox

from .print_task import PrintTask
from .simulation import PrintSimulation


class PrintQueueApp:
    """Interfaz gráfica con Tkinter para la simulación de cola de impresión."""

    def __init__(self, root):
        self.root = root
        self.root.title("Simulación de Cola de Impresión")
        self.root.geometry("900x650")
        self.tasks = []
        self._build_ui()

    def _build_ui(self):
        title = ttk.Label(
            self.root,
            text="Simulación de cola de impresión con Queue",
            font=("Arial", 16, "bold"),
        )
        title.pack(pady=10)

        form = ttk.LabelFrame(self.root, text="Agregar trabajo de impresión")
        form.pack(fill="x", padx=15, pady=10)

        ttk.Label(form, text="ID del trabajo:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.task_id_entry = ttk.Entry(form, width=20)
        self.task_id_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Cantidad de páginas:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.pages_entry = ttk.Entry(form, width=15)
        self.pages_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form, text="Momento de llegada:").grid(row=0, column=4, padx=5, pady=5, sticky="w")
        self.arrival_entry = ttk.Entry(form, width=15)
        self.arrival_entry.grid(row=0, column=5, padx=5, pady=5)

        add_button = ttk.Button(form, text="Agregar trabajo", command=self.add_task)
        add_button.grid(row=0, column=6, padx=8, pady=5)

        speed_frame = ttk.LabelFrame(self.root, text="Configuración de impresora")
        speed_frame.pack(fill="x", padx=15, pady=5)

        ttk.Label(speed_frame, text="Velocidad de impresión páginas/minuto:").pack(side="left", padx=5, pady=8)
        self.speed_entry = ttk.Entry(speed_frame, width=10)
        self.speed_entry.insert(0, "10")
        self.speed_entry.pack(side="left", padx=5)

        run_button = ttk.Button(speed_frame, text="Ejecutar simulación", command=self.run_simulation)
        run_button.pack(side="left", padx=10)

        clear_button = ttk.Button(speed_frame, text="Limpiar", command=self.clear_all)
        clear_button.pack(side="left", padx=5)

        table_frame = ttk.LabelFrame(self.root, text="Trabajos agregados")
        table_frame.pack(fill="both", padx=15, pady=10)

        columns = ("id", "pages", "arrival")
        self.task_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=8)
        self.task_table.heading("id", text="ID")
        self.task_table.heading("pages", text="Páginas")
        self.task_table.heading("arrival", text="Llegada")
        self.task_table.pack(fill="both", expand=True, padx=5, pady=5)

        output_frame = ttk.LabelFrame(self.root, text="Resultado de la simulación")
        output_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.output_text = tk.Text(output_frame, height=15, wrap="word")
        self.output_text.pack(fill="both", expand=True, padx=5, pady=5)

    def add_task(self):
        try:
            task_id = self.task_id_entry.get().strip()
            pages = int(self.pages_entry.get())
            arrival = int(self.arrival_entry.get())
            task = PrintTask(task_id, pages, arrival)
            self.tasks.append(task)
            self.task_table.insert("", "end", values=(task.task_id, task.pages, task.arrival_time))
            self.task_id_entry.delete(0, tk.END)
            self.pages_entry.delete(0, tk.END)
            self.arrival_entry.delete(0, tk.END)
        except ValueError as error:
            messagebox.showerror("Error de entrada", str(error))

    def run_simulation(self):
        try:
            if not self.tasks:
                messagebox.showwarning("Sin trabajos", "Debe agregar al menos un trabajo para simular.")
                return

            speed = int(self.speed_entry.get())
            simulation = PrintSimulation(self.tasks, pages_per_minute=speed)
            results = simulation.run()
            self.show_results(results)
        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def show_results(self, results):
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, "--- Línea de tiempo ---\n")
        for item in results["timeline"]:
            self.output_text.insert(tk.END, item + "\n")

        self.output_text.insert(tk.END, "\n--- Métricas finales ---\n")
        self.output_text.insert(tk.END, f"Cantidad total de trabajos procesados: {results['processed_count']}\n")
        self.output_text.insert(tk.END, f"Tiempo promedio de espera: {results['average_waiting_time']:.2f} minuto(s)\n")

        max_task = results["max_waiting_task"]
        if max_task:
            self.output_text.insert(
                tk.END,
                f"Trabajo con mayor tiempo de espera: {max_task.task_id} "
                f"con {max_task.waiting_time} minuto(s)\n",
            )
        else:
            self.output_text.insert(tk.END, "Trabajo con mayor tiempo de espera: Ninguno\n")

        self.output_text.insert(tk.END, f"Tamaño máximo alcanzado por la cola: {results['max_queue_size']}\n")

    def clear_all(self):
        self.tasks.clear()
        self.output_text.delete("1.0", tk.END)
        for item in self.task_table.get_children():
            self.task_table.delete(item)
