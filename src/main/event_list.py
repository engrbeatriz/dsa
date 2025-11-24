class EventNode:
    def __init__(self, title, date, time, description, posted_by):
        self.title = title
        self.date = date
        self.time = time
        self.description = description
        self.posted_by = posted_by
        self.next = None

class EventLinkedList:
    def __init__(self):
        self.head = None

    def add_event(self, title, date, time, description, posted_by):
        new_event = EventNode(title, date, time, description, posted_by)

        if not self.head:
            self.head = new_event
            return new_event

        current = self.head
        while current.next:
            current = current.next

        current.next = new_event
        return new_event

    def get_all_events(self):
        events = []
        current = self.head
        while current:
            events.append(current)
            current = current.next
        return events
