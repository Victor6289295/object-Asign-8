"""
TASK: Create an AttendanceRegister class.

Requirements:
1. The class should allow marking a student as present or absent.
2. Store attendance records in a dictionary where the student's name is the key.
3. Provide a method to check if a student was present or absent.
4. Provide a method to display the full register.

Example Usage:
    register = AttendanceRegister()
    register.mark_present("John")
    register.mark_absent("Mary")
    print(register.get_status("John"))   # "Present"
    print(register.show_register())      # {"John": "Present", "Mary": "Absent"}
"""

class AttendanceRegister:
    def __init__(self):
        
        self.records = {}
    
    def mark_attendance (self, name, status):
        self.records[name] = status
        return self.records
    def check_attendance (self, name):
        if name in self.records:
            return f"{name} was {self.records[name]}"
        else:
            return f"Not found for {name}"
    def show_register (self):
        if not self.records:
            return "No record"
        else:
            return self.records
if __name__ == "__main__":
    register = AttendanceRegister()
    register.mark_attendance("John", "Present")
    register.mark_attendance("Mary", "Absent")
    print(register.check_attendance("John"))  
    print(register.check_attendance("Mary"))
    print(register.show_register())
    register.show_register()
               