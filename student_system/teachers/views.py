from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from teachers.models import Teacher
from teachers.forms import TeacherForm


def teachers_list(request):
    teachers = Teacher.objects.all().order_by('id')
    return render(request, 'teachers/teachers_details.html', {'teachers': teachers})


def teacher_create(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f'Teacher "{teacher.name}" was added successfully.')
            return redirect('teachers_list')
    else:
        form = TeacherForm()
    return render(request, 'teachers/teacher_form.html', {
        'form': form,
        'title': 'Add Teacher',
        'submit_label': 'Add Teacher',
    })


def teacher_update(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f'Teacher "{teacher.name}" was updated successfully.')
            return redirect('teachers_list')
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'teachers/teacher_form.html', {
        'form': form,
        'teacher': teacher,
        'title': f'Edit Teacher — {teacher.name}',
        'submit_label': 'Save Changes',
    })


def teacher_delete(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    if request.method == 'POST':
        name = teacher.name
        teacher.delete()
        messages.success(request, f'Teacher "{name}" was deleted.')
        return redirect('teachers_list')
    return render(request, 'teachers/teacher_confirm_delete.html', {'teacher': teacher})
