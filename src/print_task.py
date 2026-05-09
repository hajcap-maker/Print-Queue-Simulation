class PrintTask:
    """Representa un trabajo de impresión dentro de la simulación."""

    def __init__(self, task_id, pages, arrival_time):
        self.task_id = str(task_id).strip()
        self.pages = int(pages)
        self.arrival_time = int(arrival_time)

        self.start_time = None
        self.finish_time = None
        self.waiting_time = None
        self.printing_time = None

        self.validate()

    def validate(self):
        if not self.task_id:
            raise ValueError("El identificador del trabajo no puede estar vacío.")
        if self.pages <= 0:
            raise ValueError("La cantidad de páginas debe ser mayor que cero.")
        if self.arrival_time < 0:
            raise ValueError("El momento de llegada no puede ser negativo.")

    def __repr__(self):
        return (
            f"PrintTask(id={self.task_id!r}, pages={self.pages}, "
            f"arrival_time={self.arrival_time})"
        )
