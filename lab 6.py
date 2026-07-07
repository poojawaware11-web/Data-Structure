from collections import deque

class CallCenterQueue:
    def __init__(self):
        """Initialise an empty call queue."""
        self.queue = deque()

    def addCall(self, customerID, callTime):
        """Add a call to the queue with customer ID and call time."""
        call_info = {"customerID": customerID, "callTime": callTime}
        self.queue.append(call_info)
        print(f"📞 Call added: Customer ID {customerID} at {callTime} mins.")

    def answerCall(self):
        """Answer and remove the first call from the queue."""
        if self.isQueueEmpty():
            print("📭 No calls to answer. The queue is empty.")
            return None
        answered = self.queue.popleft()
        print(f"✅ Answering call: Customer ID {answered['customerID']} (Received at {answered['callTime']} mins).")
        return answered

    def viewQueue(self):
        """View all calls currently in the queue without removing them."""
        if self.isQueueEmpty():
            print("📭 The queue is currently empty.")
            return []
        print("\n--- Current Call Queue ---")
        for index, call in enumerate(self.queue, start=1):
            print(f"{index}. Customer ID: {call['customerID']} | Received: {call['callTime']} mins")
        print("--------------------------")
        return list(self.queue)

    def isQueueEmpty(self):
        """Check if the queue is empty."""
        return len(self.queue) == 0

# --- Demonstration of the Simulation ---
if __name__ == "__main__":
    # Create call center
    cc = CallCenterQueue()

    # 1. Add incoming calls
    cc.addCall("CUST101", 2)
    cc.addCall("CUST102", 5)
    cc.addCall("CUST103", 7)

    # 2. View the active queue
    cc.viewQueue()

    # 3. Answer the first two calls (FIFO order)
    cc.answerCall()
    cc.answerCall()

    # 4. View the queue again
    cc.viewQueue()

    # 5. Check if empty
    print(f"Is queue empty? {cc.isQueueEmpty()}")

    # 6. Answer final call and check empty status again
    cc.answerCall()
    print(f"Is queue empty? {cc.isQueueEmpty()}")
