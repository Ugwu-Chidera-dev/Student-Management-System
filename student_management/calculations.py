from database import student_db

def calculate_student_average(stud_id):
    sum_score = 0
    count_avg = 0
    if stud_id in student_db:
        if student_db[stud_id]['Student Course']:
            for i in student_db[stud_id]['Student Course'].values():
                count_avg += 1
                sum_score += i
        if count_avg == 0:
            return 'No course registered'
        else:
            avg_score = sum_score / count_avg
            return avg_score
    else:
        return 'Invalid Student ID'
def find_top_student():
    students = {}
    for student in student_db:
        average_score = 0
        # sum_score = 0
        if student_db[student]['Student Course']:
            # for values in student_db[student]['Student Course'].values():
            #     sum_score += values
            value = calculate_student_average(student)
            if type(value) == float:
                average_score = value
            else:
                continue
        students[student] = average_score
    if students:
        lst_top = []
        top_score = max(students.values())
        for student in students:
            if students[student] == top_score:
                lst_top.append(f'{student}, {top_score}')
        return lst_top
    return f'No Top Student'