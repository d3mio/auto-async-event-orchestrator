
import tkinter as tk
from tkinter import ttk
import random

class EventOrchestratorStudio:
    def __init__(self, root):
        self.root = root
        self.root.title('EventOrchestrator Studio')
        self.root.configure(bg='#2b2b2b')

        # Header frame
        self.header_frame = tk.Frame(self.root, bg='#2b2b2b')
        self.header_frame.pack(fill='x')
        self.title_icon = tk.Label(self.header_frame, text='EventOrchestrator Studio', font=('Arial', 16), bg='#2b2b2b', fg='white')
        self.title_icon.pack(side='left')
        self.subtitle = tk.Label(self.header_frame, text='Visual Async Stream Processing GUI', font=('Arial', 12), bg='#2b2b2b', fg='white')
        self.subtitle.pack(side='left', padx=10)

        # Input controls frame
        self.input_controls_frame = tk.Frame(self.root, bg='#2b2b2b')
        self.input_controls_frame.pack(fill='x', pady=10)
        self.event_name_label = tk.Label(self.input_controls_frame, text='Event Name:', font=('Arial', 12), bg='#2b2b2b', fg='white')
        self.event_name_label.pack(side='left')
        self.event_name_entry = tk.Entry(self.input_controls_frame, font=('Arial', 12), width=20)
        self.event_name_entry.pack(side='left', padx=10)
        self.add_event_button = tk.Button(self.input_controls_frame, text='Add Event', command=self.add_event, font=('Arial', 12), bg='#4b4b4b', fg='white')
        self.add_event_button.pack(side='left', padx=10)

        # Visualization display frame
        self.visualization_display_frame = tk.Frame(self.root, bg='#2b2b2b')
        self.visualization_display_frame.pack(fill='both', expand=True)
        self.treeview = ttk.Treeview(self.visualization_display_frame)
        self.treeview['columns'] = ('Event Name', 'Status')
        self.treeview.column('#0', width=0, stretch='no')
        self.treeview.column('Event Name', anchor='w', width=200)
        self.treeview.column('Status', anchor='w', width=100)
        self.treeview.heading('#0', text='', anchor='w')
        self.treeview.heading('Event Name', text='Event Name', anchor='w')
        self.treeview.heading('Status', text='Status', anchor='w')
        self.treeview.pack(fill='both', expand=True)

        # Status messages frame
        self.status_messages_frame = tk.Frame(self.root, bg='#2b2b2b')
        self.status_messages_frame.pack(fill='x', pady=10)
        self.status_message_label = tk.Label(self.status_messages_frame, text='', font=('Arial', 12), bg='#2b2b2b', fg='white')
        self.status_message_label.pack(side='left')

    def add_event(self):
        event_name = self.event_name_entry.get()
        if event_name:
            self.treeview.insert('', 'end', values=(event_name, 'Processing'))
            self.status_message_label['text'] = f'Event {event_name} added successfully'
            self.event_name_entry.delete(0, 'end')
        else:
            self.status_message_label['text'] = 'Please enter event name'

if __name__ == '__main__':
    root = tk.Tk()
    app = EventOrchestratorStudio(root)
    root.mainloop()
