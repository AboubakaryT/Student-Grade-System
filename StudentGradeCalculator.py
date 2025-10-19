students = {
            "John": {"Math": 85, "Science": 92, "English": 99 }, 
            "Sebastian": {"Math":99, "Science": 100, "English": 100},
            "Emily": {"Math":70, "Science": 100, "English": 100},
            "Angela": {"Math":100, "Science": 100, "English": 100},
            "Connor": {"Math":65, "Science": 71, "English": 80}
            }
#Add a new student and their grade to the list
def add_student(name, gradeM, gradeS, gradeE):
    students[name] = {"Math": gradeM, "Science":gradeS, "English":gradeE}


#Calculate GPA of student
def calc_average(name):
    total = students[name]["Math"] + students[name]["Science"] + students[name]["English"]
    return total / 3

def get_letter_grade(average):
    if average >= 94:
        return "A+"
    elif average >= 90:
        return "A-"
    elif average >= 87:
        return "B+"
    elif average >=80:
        return "B-"
    elif average >= 77:
        return "C+"
    elif average >= 70:
        return"C-"
    elif average >=67:
        return "D+"
    elif average >= 60:
        return "D"
    elif average < 60:
        return "F"
    
def find_top_students(students):
    highest = 0
    top_student = ""
    for name,grades in students.items():
        avg = calc_average(name)
        if avg > highest:
            highest = avg
            top_student = name
    return top_student


def generate_report(students):
    for name, grades in students.items():
        print(f"Student name: {name}, GPA:{calc_average(name)}, Letter Grade: {get_letter_grade(calc_average(name))}")

generate_report(students)
