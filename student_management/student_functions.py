from database import student_db

def add_student(add_id):
    if add_id not in student_db:
        student_name = input('Enter Student Name: ')
        student_age = int(input('Enter Student Age: '))
        student_department = input('Enter Student Department: ')
        student_level = int(input('Enter Student Level: '))
        courses = {}
        no_courses = int(input('Enter Number of Courses: '))
        while no_courses <= 0:
            print('Number of courses must be greater than 0.')
            no_courses = int(input('Enter Number of Courses: '))
        while no_courses != len(courses):
            course_name = input('Enter Course Name: ')
            if course_name in courses:
                print('Already added')
            else:
                grade = int(input(f'Enter Grade for {course_name}: '))
                courses[course_name] = grade

        # student_course_list = []
        # no_courses = int(input('Enter Number of Courses: '))
        # for i in range(no_courses):
        #     course_name = input('Enter Course Name: ')
        #     student_course_list.append(course_name)
        # student_course_list = set(student_course_list)
        # no_courses = len(student_course_list)
        # student_course_list = list(student_course_list)
        # courses = {}
        # for count in range(no_courses):
        #     score = float(input(f'Enter Score for {student_course_list[count]}: '))
        #     courses[student_course_list[count]] = score
        student_db[add_id] = {
            'Student Name': student_name,
            'Student Age': student_age,
            'Student Department': student_department,
            'Student Level': student_level,
            'Student Course': courses
        }
        return 'Added Student Successfully'
    else:
        return 'Student ID already exists'
def remove_student(rem_id):
    if rem_id in student_db:
        del student_db[rem_id]
        return 'Removed Student Successfully'
    else:
        return 'Invalid Student ID'
def search_student(means_of_search):
    # status = False
    if means_of_search == 1:
        search_id = input('Enter Student ID to search: ')
        if search_id in student_db:
            print('Search Successful')
            return student_db[search_id]
        else:
            return 'Invalid Student ID'
    elif means_of_search == 2:
        search_name = input('Enter Student Name to search: ')
        info = []
        for student in student_db:
            if search_name in student_db[student]['Student Name']:
                # status = True
                print('Search Successful')
                info.append(student_db[student])
        if info:
            return info
        # if not status:
        return 'Name is not found'
    elif means_of_search == 3:
        search_department = input('Enter department to search: ')
        info = []
        for student in student_db:
            if search_department in student_db[student]['Student Department']:
                # status = True
                print('Search Successful')
                info.append(student_db[student])
        if info:
            return info
        # if not status:
        return 'Department is not found'
    else:
        return 'Invalid option'
def display_students(sid = ''):
    if sid:
        if sid in student_db:
            print(f'Student ID: {sid}')
            print(f'Name: {student_db[sid]["Student Name"]}')
            print(f'Age: {student_db[sid]["Student Age"]}')
            print(f'Department: {student_db[sid]["Student Department"]}')
            print(f'Level: {student_db[sid]["Student Level"]}')
            print(f'Course: {student_db[sid]["Student Course"]}')
        else:
            print('Invalid Student ID')
    else:
        for stud in student_db:
            print('--------------------------------')
            print(f'Student ID: {stud}')
            print(f'Name: {student_db[stud]["Student Name"]}')
            print(f'Age: {student_db[stud]["Student Age"]}')
            print(f'Department: {student_db[stud]["Student Department"]}')
            print(f'Level: {student_db[stud]["Student Level"]}')
            print(f'Course: {student_db[stud]["Student Course"]}')
