from .queue_custom import Queue
from .printer import Printer


class PrintSimulation:
    """Controla la llegada, cola, procesamiento y métricas de la simulación."""

    def __init__(self, tasks=None, pages_per_minute=10):
        self.tasks = sorted(tasks or [], key=lambda task: task.arrival_time)
        self.printer = Printer(pages_per_minute)
        self.queue = Queue()
        self.processed_tasks = []
        self.max_queue_size = 0
        self.timeline = []

    def add_task(self, task):
        self.tasks.append(task)
        self.tasks.sort(key=lambda t: t.arrival_time)

    def run(self):
        if not self.tasks:
            return {
                "processed_count": 0,
                "average_waiting_time": 0,
                "max_waiting_task": None,
                "max_queue_size": 0,
                "processed_tasks": [],
                "timeline": ["No hay trabajos para simular."],
            }

        pending_tasks = list(self.tasks)
        current_time = 0

        while pending_tasks or not self.queue.is_empty():
            while pending_tasks and pending_tasks[0].arrival_time <= current_time:
                task = pending_tasks.pop(0)
                self.queue.enqueue(task)
                self.max_queue_size = max(self.max_queue_size, self.queue.size())
                self.timeline.append(
                    f"Minuto {current_time}: llegó el trabajo {task.task_id} y entró a la cola."
                )

            if not self.queue.is_empty() and self.printer.is_free(current_time):
                task = self.queue.dequeue()
                processed = self.printer.process_task(task, current_time)
                self.processed_tasks.append(processed)
                self.timeline.append(
                    f"Minuto {processed.start_time}: se imprime {processed.task_id} "
                    f"({processed.pages} páginas). Finaliza en minuto {processed.finish_time}. "
                    f"Espera: {processed.waiting_time} minuto(s)."
                )
                current_time = processed.finish_time
                self.printer.release()
            else:
                if pending_tasks and self.queue.is_empty():
                    current_time = pending_tasks[0].arrival_time
                else:
                    current_time += 1

        return self.calculate_metrics()

    def calculate_metrics(self):
        if not self.processed_tasks:
            return {
                "processed_count": 0,
                "average_waiting_time": 0,
                "max_waiting_task": None,
                "max_queue_size": self.max_queue_size,
                "processed_tasks": [],
                "timeline": self.timeline,
            }

        total_waiting = sum(task.waiting_time for task in self.processed_tasks)
        average_waiting = total_waiting / len(self.processed_tasks)
        max_waiting_task = max(self.processed_tasks, key=lambda task: task.waiting_time)

        return {
            "processed_count": len(self.processed_tasks),
            "average_waiting_time": average_waiting,
            "max_waiting_task": max_waiting_task,
            "max_queue_size": self.max_queue_size,
            "processed_tasks": self.processed_tasks,
            "timeline": self.timeline,
        }
