from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from students.models import Student
from students.forms import StudentForm


def home(request):
    return redirect('students_list')


def students(request, id):
    student = get_object_or_404(Student, id=id)
    return HttpResponse(f"Students Page {student.name}")


def login(request):
    return HttpResponse("Login Page")


# Student CRUD
def students_list(request):
    retrieve = Student.objects.all().order_by('id')
    return render(request, 'students/students_details.html', {"students": retrieve})


def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Student "{student.name}" was added successfully.')
            return redirect('students_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Add Student',
        'submit_label': 'Add Student',
    })


def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'Student "{student.name}" was updated successfully.')
            return redirect('students_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {
        'form': form,
        'student': student,
        'title': f'Edit Student — {student.name}',
        'submit_label': 'Save Changes',
    })


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        name = student.name
        student.delete()
        messages.success(request, f'Student "{name}" was deleted.')
        return redirect('students_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})
