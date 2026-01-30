
# class Student:
#     def __init__(self, name, age, course):
#         self.name=name
#         self.age=age
#         self.course=course
#     def show(self):
#         print(f"Студент: {self.name} років {self.age} курс {self.course}")
#     def rename(self, new_course):
#         self.course=new_course
        
        
# event=Student("Саша","18","соціальні та поведінкові науки")
# event1=Student('Маша','19',"філологічний")
# event.show()
# event.rename('медичний')
# event.show()
# event1.show()



# class Task:
#     def __init__(self, title,completed=False):
#         self.title=title
#         self.completed=completed
#     def show(self):
#         self.completed=True 
#         print(f"{self.title} виконано ")
# task=Task("Прочитати інформацію про методи")
# print("зaвдання: {task.title}  Виконано: {task.completed}")
# tasks = [
# Task("Bивчити Python"), 
# Task("Написати програму"),
# Task("Протестувати код")
# ]
# tasks [1].show()
# print("Список")
# for task in tasks:
#     status = "Bиконано" if task.completed else "He виконaно" 
#     print(f" {task.title}: {status}")



# class Event:
#     def __init__(self, title, date,description):
#         self.title=title
#         self.date=date
#         self.description= description
#     def show(self):
#         print(f"Заплановано: {self.title} на дату {self.date} ")
#     def update_description(self, new_description):
#         self.title=new_description

# event=Event("Засідання","2023-04-15","sda")
# event1=Event('Конференція','2025-05-15',"da")
# event2=Event("Прогулянка","2024-06-15","adada")
# event.show()
# event2.update_description('Лекція по ООП')
# event.show()
# event1.show()
# event2.show()