from django.db import models

# 1. Class Table
class ClassLevel(models.Model):
    class_name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.class_name

# 2. Session/Year Table (e.g., 2023, 2024)
class SessionYear(models.Model):
    year_name = models.CharField(max_length=20, unique=True) # e.g., 2023-24
    def __str__(self):
        return self.year_name

# 3. Student Table
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20)
    class_level = models.ForeignKey(ClassLevel, on_delete=models.CASCADE)
    session = models.ForeignKey(SessionYear, on_delete=models.CASCADE) # Naya Field

    def __str__(self):
        return f"{self.name} - {self.roll_number} ({self.session.year_name})"

# 4. Mark Table
class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject_name = models.CharField(max_length=100)
    marks_obtained = models.IntegerField()
    total_marks = models.IntegerField(default=100)

    def __str__(self):
        return f"{self.student.name} - {self.subject_name}"