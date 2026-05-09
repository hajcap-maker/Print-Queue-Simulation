class Queue:
    """Cola FIFO implementada manualmente para trabajos de impresión."""

    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Agrega un elemento al final de la cola."""
        self._items.append(item)

    def dequeue(self):
        """Retira y devuelve el primer elemento de la cola."""
        if self.is_empty():
            raise IndexError("No se puede retirar un elemento: la cola está vacía.")
        return self._items.pop(0)

    def peek(self):
        """Devuelve el primer elemento sin retirarlo."""
        if self.is_empty():
            return None
        return self._items[0]

    def is_empty(self):
        """Indica si la cola está vacía."""
        return len(self._items) == 0

    def size(self):
        """Devuelve el tamaño actual de la cola."""
        return len(self._items)

    def clear(self):
        """Vacía completamente la cola."""
        self._items.clear()

    def to_list(self):
        """Devuelve una copia de los elementos de la cola."""
        return list(self._items)
