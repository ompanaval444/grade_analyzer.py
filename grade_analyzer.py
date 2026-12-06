def calculate_grade(average):
    """Determine the letter grade based on the average mark."""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

def check_status(average, passing_score=60):
    """Determine pass/fail status based on a passing threshold."""
    return "Passed" if average >= passing_score else "Failed"

def analyze_student_performance(students_data):
    """
    Analyzes marks and prints a performance report.
    Takes a list of student dictionaries.
    """
    print("\n" + "="*60)
    print(f"{'ACADEMIC PERFORMANCE REPORT':^60}")
    print("="*60)
    print(f"{'Name':<15} | {'Total Marks':<12} | {'Average':<8} | {'Grade':<6} | {'Status':<8}")
    print("-"*60)
    
    total_class_marks = 0
    num_students = len(students_data)
    
    for student in students_data:
        name = student['name']
        marks = student['marks']
        
        # Calculations using built-in functions
        total = sum(marks)
        avg = total / len(marks) if marks else 0
        grade = calculate_grade(avg)
        status = check_status(avg)
        
        total_class_marks += avg
        
        print(f"{name:<15} | {total:<12.2f} | {avg:<8.2f} | {grade:<6} | {status:<8}")
    
    print("="*60)
    if num_students > 0:
        class_average = total_class_marks / num_students
        print(f"Class Size: {num_students}")
        print(f"Overall Class Average: {class_average:.2f}%")
    else:
        print("No student data available.")
    print("="*60)

# Sample dataset of students and their marks in 5 subjects
student_records = [
    {
        "name": "Alice",
        "marks": [85, 92, 78, 90, 88]
    },
    {
        "name": "Bob",
        "marks": [55, 60, 58, 62, 45]
    },
    {
        "name": "Charlie",
        "marks": [72, 75, 80, 68, 74]
    },
    {
        "name": "Diana",
        "marks": [95, 98, 91, 100, 94]
    },
    {
        "name": "Evan",
        "marks": [40, 55, 50, 48, 62]
    }
]

# Run the performance analysis
analyze_student_performance(student_records)