class Teacher:  
    # Зберігання інформації про вчителя
    def __init__(self, first_name: str, last_name: str, age: int, email: str, can_teach_subjects: set):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()

def create_schedule(subjects: set, teachers: list):

    # Робимо копії
    subjects_left = set(subjects)
    teachers_list = list(teachers) 
    schedule = [] # фінальний розклад

    while subjects_left:
        best_teacher = None
        best_count = 0 

        for teacher in teachers_list:
            matches = teacher.can_teach_subjects.intersection(subjects_left)
            match_count = len(matches)

            # Жадібний вибір:
            if match_count > best_count:
                best_count = match_count
                best_teacher = teacher
                
            # Обираємо молодшого
            elif match_count == best_count and match_count > 0:
                if best_teacher is None or teacher.age < best_teacher.age:
                    best_teacher = teacher
        
        # Якщо не знайшли викладача, який може покрити хоча б один з решти предметів - розклад скласти неможливо.
        if best_teacher is None:
            print(f"Помилка: Неможливо знайти викладача для предметів: {subjects_left}")
            return None

        subjects_assigned = best_teacher.can_teach_subjects.intersection(subjects_left)
        best_teacher.assigned_subjects = subjects_assigned
        schedule.append(best_teacher)

    
        subjects_left.difference_update(subjects_assigned)
        
        # Видаляємо викладача з пулу доступних
        teachers_list.remove(best_teacher)

    # Якщо ми вийшли з циклу, значить subjects_left порожня. Всі предмети покрито.

    return schedule

if __name__ == '__main__':
    # Предмети
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Створення списку викладачів
    teachers_data = [
        ("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {'Математика', 'Фізика'}),
        ("Марія", "Петренко", 38, "m.petrenko@example.com", {'Хімія'}),
        ("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {'Інформатика', 'Математика'}),
        ("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {'Біологія', 'Хімія'}),
        ("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {'Фізика', 'Інформатика'}),
        ("Олена", "Гриценко", 42, "o.grytsenko@example.com", {'Біологія'})
    ]
    teachers = []
    for data in teachers_data:
        # Створюємо об'єкт і додаємо в список
        t = Teacher(data[0], data[1], data[2], data[3], data[4])
        teachers.append(t)

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print('\n'  "====================== Розклад занять ======================")
        total_teachers = len(schedule)
        print(f"Всього залучено викладачів: {total_teachers}\n")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            # Виводимо тільки ті предмети призначені
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
  
              
