import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.queue_custom import Queue
from src.print_task import PrintTask
from src.printer import Printer
from src.simulation import PrintSimulation


def test_queue_basic_operation():
    queue = Queue()
    queue.enqueue("A")
    queue.enqueue("B")

    assert queue.size() == 2
    assert queue.dequeue() == "A"
    assert queue.dequeue() == "B"
    assert queue.is_empty()


def test_queue_fifo_order():
    queue = Queue()
    tasks = [PrintTask("T1", 2, 0), PrintTask("T2", 3, 1), PrintTask("T3", 4, 2)]

    for task in tasks:
        queue.enqueue(task)

    assert queue.dequeue().task_id == "T1"
    assert queue.dequeue().task_id == "T2"
    assert queue.dequeue().task_id == "T3"


def test_printer_process_task():
    printer = Printer(pages_per_minute=5)
    task = PrintTask("T1", 10, 0)

    processed = printer.process_task(task, current_time=0)

    assert processed.printing_time == 2
    assert processed.start_time == 0
    assert processed.finish_time == 2
    assert processed.waiting_time == 0


def test_simulation_metrics():
    tasks = [
        PrintTask("T1", 10, 0),
        PrintTask("T2", 5, 1),
        PrintTask("T3", 5, 1),
    ]

    simulation = PrintSimulation(tasks, pages_per_minute=5)
    results = simulation.run()

    assert results["processed_count"] == 3
    assert results["max_queue_size"] >= 1
    assert results["average_waiting_time"] >= 0
    assert results["max_waiting_task"] is not None


def test_empty_simulation():
    simulation = PrintSimulation([], pages_per_minute=5)
    results = simulation.run()

    assert results["processed_count"] == 0
    assert results["average_waiting_time"] == 0
    assert results["max_waiting_task"] is None
