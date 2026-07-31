class Student:

  next_student_id = 1001

  def __init__(self, student_name):  # name, id, chosen courses
    self.student_name = student_name
    self.student_id = Student.next_student_id
    Student.next_student_id += 1
    self.course_collection = {} # Mathematics object : 90

  def enroll_course(self, course):
    self.course_collection[course] = None
    print(f"Successfully enrolled in {course.course_name}")

  def add_grade(self, course, grade):
    self.course_collection[course] = grade
    print("Added grade")

  def calculate_average(self):
    if None in self.course_collection.values():
      print("Not all grades were assigned")
    else:
      average = sum(self.course_collection.values()) / len(self.course_collection)
      return average

  def display_student(self):
    print(f"Student Name: {self.student_name}")
    print(f"Student ID: {self.student_id}")
    for course, grade in self.course_collection.items():
      print(f"Courses: {course.course_name, grade}")
    print(f"Average: {self.calculate_average()}")


class Course:

  next_course_id = 101

  def __init__(self, course_name):
    self.course_name = course_name
    self.course_id = Course.next_course_id
    Course.next_course_id += 1

  def display_course(self):
    print(f"Course: {self.course_name}")
    print(f"ID: {self.course_id}")

  

def main():

  course_library = {}
  math = Course("Mathematics")
  physics = Course("Physics")
  economics = Course("Economics")
  course_library[math.course_id] = math
  course_library[physics.course_id] = physics
  course_library[economics.course_id] = economics

  student_library = {}
  olivia = Student("Olivia")
  selina = Student("Selina")
  student_library[olivia.student_id] = olivia
  student_library[selina.student_id] = selina

  is_running = True
  while is_running:
    print("********** Welcome to the school system **********")
    student_id_input = int(input("Enter your Student ID: "))
    if student_id_input in student_library.keys():
      student = student_library[student_id_input]
    print("1.enroll 2.add_grade 3.calculate_average 4.display_yourself 5.quit")
    choice = input("What do you want? (1, 2, 3, 4, 5): ")

    if choice == "1":
      for course_id, course in course_library.items():
        print(course_id, course.course_name)
      course_id_input = int(input("Course ID: "))
      if course_id_input in course_library.keys():
        course = course_library[course_id_input]
        student.enroll_course(course)
      else:
        print("Error")

    elif choice == "2":
      course_id_input2 = int(input("Course ID: "))
      if course_id_input2 in student.course_collection.keys():
        course = course_library[course_id_input2]
        grade = int(input("Grade: "))
        student.add_grade(course, grade)
    
    elif choice == "3":
      student.calculate_average()

    elif choice == "4":
      student.display_student()

    elif choice == "5":
      is_running = False
    

main()

print("Good job, you did it again!")
