"""
Student Registration System
This module provides functionality to manage student records with operations like:
- Add students
- Delete students
- List students
- Update student information
"""

class StudentRegistry:
    """A simple student registration system"""
    
    def __init__(self):
        """Initialize the student registry"""
        self.students = {}
        self.student_id_counter = 1
    
    def add_student(self, name, email, phone, major):
        """
        Add a new student to the registry
        
        Args:
            name (str): Student's full name
            email (str): Student's email address
            phone (str): Student's phone number
            major (str): Student's major/field of study
        
        Returns:
            int: The ID assigned to the new student
        """
        student_id = self.student_id_counter
        self.students[student_id] = {
            'id': student_id,
            'name': name,
            'email': email,
            'phone': phone,
            'major': major
        }
        self.student_id_counter += 1
        print(f"✓ Student '{name}' added successfully with ID: {student_id}")
        return student_id
    
    def delete_student(self, student_id):
        """
        Delete a student from the registry
        
        Args:
            student_id (int): The ID of the student to delete
        
        Returns:
            bool: True if deletion was successful, False otherwise
        """
        if student_id in self.students:
            name = self.students[student_id]['name']
            del self.students[student_id]
            print(f"✓ Student '{name}' (ID: {student_id}) deleted successfully")
            return True
        else:
            print(f"✗ Student with ID {student_id} not found")
            return False
    
    def list_students(self, limit=None):
        """
        List all or limited number of students in the registry
        
        Args:
            limit (int, optional): Maximum number of students to list. Defaults to None (all)
        
        Returns:
            list: List of student dictionaries
        """
        if not self.students:
            print("✗ No students in the registry")
            return []
        
        students_list = list(self.students.values())
        
        if limit:
            students_list = students_list[:limit]
        
        print(f"\n{'='*80}")
        print(f"{'ID':<5} {'Name':<20} {'Email':<30} {'Phone':<15} {'Major':<10}")
        print(f"{'='*80}")
        
        for student in students_list:
            print(f"{student['id']:<5} {student['name']:<20} {student['email']:<30} {student['phone']:<15} {student['major']:<10}")
        
        print(f"{'='*80}\n")
        return students_list
    
    def update_student(self, student_id, **kwargs):
        """
        Update student information
        
        Args:
            student_id (int): The ID of the student to update
            **kwargs: Fields to update (name, email, phone, major)
        
        Returns:
            bool: True if update was successful, False otherwise
        """
        if student_id not in self.students:
            print(f"✗ Student with ID {student_id} not found")
            return False
        
        valid_fields = {'name', 'email', 'phone', 'major'}
        for field, value in kwargs.items():
            if field in valid_fields:
                self.students[student_id][field] = value
            else:
                print(f"⚠ Unknown field '{field}' ignored")
        
        print(f"✓ Student (ID: {student_id}) updated successfully")
        return True
    
    def get_student(self, student_id):
        """
        Get a specific student's information
        
        Args:
            student_id (int): The ID of the student to retrieve
        
        Returns:
            dict: Student information or None if not found
        """
        return self.students.get(student_id, None)
    
    def get_total_students(self):
        """
        Get the total number of students in the registry
        
        Returns:
            int: Total number of students
        """
        return len(self.students)


def main():
    """Main function to demonstrate the student registration system"""
    registry = StudentRegistry()
    
    print("="*80)
    print("STUDENT REGISTRATION SYSTEM")
    print("="*80 + "\n")
    
    # Add students
    print("Adding students...")
    registry.add_student("Alice Johnson", "alice@example.com", "555-0101", "Computer Science")
    registry.add_student("Bob Smith", "bob@example.com", "555-0102", "Engineering")
    registry.add_student("Carol Williams", "carol@example.com", "555-0103", "Business")
    registry.add_student("David Brown", "david@example.com", "555-0104", "Mathematics")
    
    # List all students
    print("Listing all students...")
    registry.list_students()
    
    # List first 4 students
    print("Listing first 4 students...")
    registry.list_students(limit=4)
    
    # Update a student's information
    print("Updating student with ID 2...")
    registry.update_student(2, major="Software Engineering", phone="555-0205")
    
    # Get specific student
    student = registry.get_student(2)
    print(f"Student with ID 2: {student}\n")
    
    # Delete a student
    print("Deleting student with ID 1...")
    registry.delete_student(1)
    
    # List students after deletion
    print("Listing students after deletion...")
    registry.list_students()
    
    print(f"Total students in registry: {registry.get_total_students()}")


if __name__ == "__main__":
    main()