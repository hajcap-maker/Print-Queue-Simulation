import math


class Printer:
    """Representa una impresora que procesa un trabajo a la vez."""

    def __init__(self, pages_per_minute=10):
        self.pages_per_minute = int(pages_per_minute)
        self.current_task = None
        self.busy_until = 0
        self.validate()

    def validate(self):
        if self.pages_per_minute <= 0:
            raise ValueError("La velocidad de la impresora debe ser mayor que cero.")

    def is_free(self, current_time):
        return self.current_task is None or current_time >= self.busy_until

    def calculate_printing_time(self, task):
        """Calcula el tiempo de impresión en minutos, redondeando hacia arriba."""
        return max(1, math.ceil(task.pages / self.pages_per_minute))

    def process_task(self, task, current_time):
        """Procesa un trabajo y calcula inicio, fin y espera."""
        start_time = max(current_time, task.arrival_time)
        printing_time = self.calculate_printing_time(task)
        finish_time = start_time + printing_time

        task.start_time = start_time
        task.printing_time = printing_time
        task.finish_time = finish_time
        task.waiting_time = start_time - task.arrival_time

        self.current_task = task
        self.busy_until = finish_time
        return task

    def release(self):
        self.current_task = None
