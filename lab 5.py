from collections import deque
from datetime import datetime

class Event:
    def __init__(self, event_id: str, name: str, priority: str = "Normal"):
        self.event_id = event_id
        self.name = name
        self.priority = priority
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def __str__(self):
        return f"[ID: {self.event_id}] {self.name} ({self.priority}) - Created at: {self.timestamp}"


class EventProcessor:
    def __init__(self):
        # Using deque for efficient FIFO operations
        self.queue = deque()

    def add_event(self, event_id: str, name: str, priority: str = "Normal") -> None:
        """Adds a new event to the end of the queue."""
        new_event = Event(event_id, name, priority)
        self.queue.append(new_event)
        print(f"➕ Event Added: {new_event}")

    def process_next_event(self) -> None:
        """Processes and removes the oldest event (First In, First Out)."""
        if not self.queue:
            print("📭 No pending events to process.")
            return
        
        processed_event = self.queue.popleft()
        print(f"⚙️ Processing Event: {processed_event}")

    def display_pending_events(self) -> None:
        """Displays all events currently waiting in the queue."""
        if not self.queue:
            print("📋 Queue is empty. No pending events.")
            return
        
        print(f"\n📋 Pending Events Queue ({len(self.queue)} item(s)):")
        for index, event in enumerate(self.queue, start=1):
            print(f"  {index}. {event}")
        print()

    def cancel_event(self, event_id: str) -> None:
        """Removes a specific event from the queue if it hasn't been processed yet."""
        target_event = None
        
        # Look for the event with the matching ID
        for event in self.queue:
            if event.event_id == event_id:
                target_event = event
                break
                
        if target_event:
            self.queue.remove(target_event)
            print(f"❌ Event Canceled: {target_event}")
        else:
            print(f"⚠️ Cancel Failed: Event ID '{event_id}' not found in the pending queue.")


# --- System Demonstration ---
if __name__ == "__main__":
    system = EventProcessor()

    print("--- 1. Adding Events ---")
    system.add_event("EVT-101", "User Login")
    system.add_event("EVT-102", "Payment Processed", "High")
    system.add_event("EVT-103", "File Uploaded")

    system.display_pending_events()

    print("--- 2. Processing First Event ---")
    system.process_next_event() # Should process EVT-101

    system.display_pending_events()

    print("--- 3. Canceling an Event ---")
    system.cancel_event("EVT-102") # Cancels payment event

    system.display_pending_events()

    print("--- 4. Handling Missing Event Cancellation ---")
    system.cancel_event("EVT-999") 
