print('CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI')

while True:

    while True:
        employee_id = input('nhập mã: ').strip()

        if employee_id == '':
            print('không hợp lệ')
        else:
            break

    while True:
        employee_name = input('nhập tên: ').strip()

        if employee_name == '':
            print('không hợp lệ')
        else:
            break

    while True:
        current_salary = float(input('nhập lương: '))

        if current_salary <= 0:
            print('không hợp lệ')
        else:
            break

    while True:
        performance_score = float(
            input('nhập KPI (1.0-5.0): ')
        )

        if performance_score < 1.0 or performance_score > 5.0:
            print('không hợp lệ')
        else:
            break

    while True:
        experience_years = int(
            input('năm kinh nghiệm: ')
        )

        if experience_years < 0:
            print('không hợp lệ')
        else:
            break

    print('-- CẬP NHẬT --')
    print('mã nhân viên:', employee_id)
    print('tên nhân viên:', employee_name)
    print('lương:', current_salary)
    print('KPI:', performance_score)
    print('năm kinh nghiệm:', experience_years)

    print('===============================')
    print('        IT SYSTEM LOG')
    print('===============================')

    print('employee_id        |', type(employee_id))
    print('employee_name      |', type(employee_name))
    print('current_salary     |', type(current_salary))
    print('performance_score  |', type(performance_score))
    print('experience_years   |', type(experience_years))

    choice = input(
        'bạn có muốn thêm ko (y/n): '
    ).strip().lower()

    if choice == 'n':
        print('tạm biệt')
        break

    