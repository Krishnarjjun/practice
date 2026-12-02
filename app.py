students = []

def add_sudents(name , roll):
    student = {"name" : name, 'roll' : roll}

    students.append(student)
    return students
def get_student():
    return students

if __name__ == "__main__":
    add_sudents("Krishna", 124)

    print(get_student())    