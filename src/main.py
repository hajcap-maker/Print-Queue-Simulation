import tkinter as tk

try:
    from .interface import PrintQueueApp
except ImportError:
    from interface import PrintQueueApp


def main():
    root = tk.Tk()
    app = PrintQueueApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
