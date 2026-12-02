emp = []

def add_sudents(name , roll):
    student = {"name" : name, 'roll' : roll}

    emp.append(student)
    return emp
def get_student():
    return emp

if __name__ == "__main__":
    add_sudents("Krishna", 124)

    print(get_student())    