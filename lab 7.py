class StudentNode:
    """Represents a single student record node in the Doubly Linked List."""
    def __init__(self, roll_no: int, name: str, marks: float):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        self.prev = None
        self.next = None


class StudentRecordSystem:
    """Manages student records using a Doubly Linked List."""
    def __init__(self):
        self.head = None
        self.tail = None

    # 1. ADD RECORD (Appends to the end of the list)
    def add_record(self, roll_no: int, name: str, marks: float):
        if self.search_record(roll_no):
            print(f"❌ Error: Student with Roll No {roll_no} already exists!")
            return False
        
        new_node = StudentNode(roll_no, name, marks)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        print("✅ Record added successfully!")
        return True

    # 2. SEARCH RECORD (Returns the node if found, else None)
    def search_record(self, roll_no: int) -> StudentNode:
        current = self.head
        while current:
            if current.roll_no == roll_no:
                return current
            current = current.next
        return None

    # 3. DELETE RECORD
    def delete_record(self, roll_no: int):
        target = self.search_record(roll_no)
        if not target:
            print("❌ Error: Record not found!")
            return False

        if target == self.head:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
                self.tail = None  # List became empty
        elif target == self.tail:
            self.tail = self.tail.prev
            if self.tail:
                self.tail.next = None
        else:
            target.prev.next = target.next
            target.next.prev = target.prev

        del target
        print(f"✅ Record with Roll No {roll_no} deleted successfully!")
        return True

    # 4. UPDATE RECORD
    def update_record(self, roll_no: int, new_name: str, new_marks: float):
        target = self.search_record(roll_no)
        if not target:
            print("❌ Error: Record not found!")
            return False
        
        target.name = new_name
        target.marks = new_marks
        print("✅ Record updated successfully!")
        return True

    # 5. SORT RECORDS (Bubble Sort implementation on node values)
    # criteria: 'roll_no' or 'marks'
    def sort_records(self, criteria: str):
        if not self.head or not self.head.next:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next:
                val1 = getattr(current, criteria)
                val2 = getattr(current.next, criteria)
                
                if val1 > val2:
                    # Swap the internal data of the nodes
                    current.roll_no, current.next.roll_no = current.next.roll_no, current.roll_no
                    current.name, current.next.name = current.next.name, current.name
                    current.marks, current.next.marks = current.next.marks, current.marks
                    swapped = True
                current = current.next

    # 6. DISPLAY RECORDS
    def display_records(self, ascending: bool = True):
        if not self.head:
            print("📭 No records found.")
            return

        print("\n" + "="*45)
        print(f"{'Roll No':<10} | {'Name':<20} | {'Marks':<10}")
        print("="*45)

        # Traverse head-to-tail for ascending, tail-to-head for descending
        current = self.head if ascending else self.tail
        while current:
            print(f"{current.roll_no:<10} | {current.name:<20} | {current.marks:<10.2f}")
            current = current.next if ascending else current.prev
        print("="*45)


# Command Line Interface (CLI)
def main():
    sms = StudentRecordSystem()

    # Pre-populating some records for immediate testing
    sms.add_record(102, "Alice Smith", 88.5)
    sms.add_record(101, "Bob Jones", 92.0)
    sms.add_record(103, "Charlie Brown", 79.5)

    while True:
        print("\n--- STUDENT RECORD SYSTEM MENU ---")
        print("1. Add Student Record")
        print("2. Delete Student Record")
        print("3. Update Student Record")
        print("4. Search Student Record")
        print("5. Sort and Display Records")
        print("6. Exit")
        
        try:
            choice = int(input("Enter choice (1-6): "))
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
            continue

        if choice == 1:
            try:
                r_no = int(input("Enter Roll No: "))
                name = input("Enter Student Name: ").strip()
                marks = float(input("Enter Marks: "))
                sms.add_record(r_no, name, marks)
            except ValueError:
                print("❌ Invalid entry! Roll No must be integer, Marks must be numeric.")

        elif choice == 2:
            try:
                r_no = int(input("Enter Roll No to delete: "))
                sms.delete_record(r_no)
            except ValueError:
                print("❌ Invalid input!")

        elif choice == 3:
            try:
                r_no = int(input("Enter Roll No to update: "))
                existing = sms.search_record(r_no)
                if existing:
                    print(f"Current Info -> Name: {existing.name}, Marks: {existing.marks}")
                    new_name = input("Enter New Name: ").strip()
                    new_marks = float(input("Enter New Marks: "))
                    sms.update_record(r_no, new_name, new_marks)
                else:
                    print("❌ Record not found!")
            except ValueError:
                print("❌ Invalid input!")

        elif choice == 4:
            try:
                r_no = int(input("Enter Roll No to search: "))
                student = sms.search_record(r_no)
                if student:
                    print(f"🔍 Found! Name: {student.name} | Marks: {student.marks}")
                else:
                    print("❌ Record not found!")
            except ValueError:
                print("❌ Invalid input!")

        elif choice == 5:
            print("\nSort by:\n1. Roll Number\n2. Marks")
            c_choice = input("Enter choice (1 or 2): ").strip()
            criteria = "roll_no" if c_choice == "1" else "marks" if c_choice == "2" else None
            
            if not criteria:
                print("❌ Invalid sorting criteria.")
                continue

            print("\nOrder:\n1. Ascending\n2. Descending")
            o_choice = input("Enter choice (1 or 2): ").strip()
            ascending = True if o_choice == "1" else False if o_choice == "2" else None

            if ascending is None:
                print("❌ Invalid ordering criteria.")
                continue

            # First sort structurally, then display via target direction
            sms.sort_records(criteria)
            sms.display_records(ascending=ascending)

        elif choice == 6:
            print("Exiting program. Goodbye!")
            break
        else:
            print("❌ Invalid option. Choose between 1 and 6.")


if __name__ == "__main__":
    main()
