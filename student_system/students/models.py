from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    course = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    year_level = models.IntegerField(default=1)
    student_id = models.CharField(max_length=20, unique=True, blank=True)

    def save(self, *args, **kwargs):

        if not self.student_id or self.student_id == "22-SN-0000":
            last_student = (
                Student.objects.filter(student_id__startswith="22-SN-")
                .order_by("student_id")
                .last()
            )
            if last_student:
                try:
                    last_number = int(last_student.student_id.split("-")[-1])
                    new_number = last_number + 1
                except (ValueError, IndexError):
                    new_number = 1
            else:
                new_number = 1

            while Student.objects.filter(student_id=f"22-SN-{new_number:04d}").exists():
                new_number += 1

            self.student_id = f"22-SN-{new_number:04d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student_id} - {self.name}"


class Teacher(models.Model):
    name = models.CharField(max_length=200)
    department = models.CharField(max_length=200)
    subject = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    teacher_id = models.CharField(max_length=20, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.teacher_id or self.teacher_id == "22-TC-0000":
            last_teacher = (
                Teacher.objects.filter(teacher_id__startswith="22-TC-")
                .order_by("teacher_id")
                .last()
            )
            if last_teacher:
                try:
                    last_number = int(last_teacher.teacher_id.split("-")[-1])
                    new_number = last_number + 1
                except (ValueError, IndexError):
                    new_number = 1
            else:
                new_number = 1

            while Teacher.objects.filter(teacher_id=f"22-TC-{new_number:04d}").exists():
                new_number += 1

            self.teacher_id = f"22-TC-{new_number:04d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.teacher_id} - {self.name}"
