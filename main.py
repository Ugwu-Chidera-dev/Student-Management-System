import os

from student_management import add_student, remove_student, search_student, display_students
from student_management import calculate_student_average, find_top_student

def opt():
    option = int(input('''Select a Service (Input should be in digits)
    1. Add Student
    2. Remove Student
    3. Search Student
    4. Calculate Average
    5. Find Top Student
    6. Display Students
    7. Exit
    \nInput: '''))
    return option
def main():
    app_name = os.environ.get("APP_NAME", 'Student Management System')
    print(f'----- {app_name} -----')
    options = opt()
    while options != 7:
        if options == 1:
            print('----- Add Student Service -----')
            student_id = input('Enter Student ID: ')
            print(f'Status: {add_student(student_id)}')
        elif options == 2:
            print('----- Remove Student Service -----')
            removal_id = input('Enter Student ID: ')
            print(f'Status: {remove_student(removal_id)}')
        elif options == 3:
            print('----- Search Student Service -----')
            search_means = int(input('''Enter means of search (Input should be in digits):
                        1. Student ID
                        2. Student Name
                        3. Student Department
                        \nInput: '''))
            print(f'{search_student(search_means)}')
        elif options == 4:
            student_id = input('Enter Student ID: ')
            print('----- Calculate Average Student Score -----')
            print(f'Average Student Score: {calculate_student_average(student_id)}')
        elif options == 5:
            print('----- Find Top Student Service -----')
            print(f'Top Student: {find_top_student()}')
        elif options == 6:
            print('----- Display All Students Service -----')
            op = int(input('''Choose an option (Input should be in digits):
            1. Display All
            2. Display by Student ID
            \nInput: '''))
            if op == 1:
                display_students()
            else:
                stu_id = input('Enter Student ID: ')
                display_students(stu_id)
        elif options == 7:
            print('Exit Processed')
            break
        else:
            print('Invalid option')
        options = opt()

    print('End Program')

if __name__ == '__main__':
    main()
