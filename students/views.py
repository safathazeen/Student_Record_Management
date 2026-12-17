from django.db.models import Q
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_http_methods

from students.forms import StudentForm
from students.models import Student


@require_GET
def student_list(request):
    query = request.GET.get('q', '').strip()
    students = Student.objects.all()
    total_students = students.count()
    if query:
        students = students.filter(
            Q(student_name__icontains=query) |
            Q(roll_number__icontains=query)
        )
    return render(request, 'students/student_list.html', {
        'students': students.order_by('roll_number'),
        'total_students': total_students,
        'query': query,
    })


@require_http_methods(['GET', 'POST'])
def add_student(request):
    form = StudentForm(
        request.POST if request.method == 'POST' else None
    )
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
        messages.error(request, 'Please correct the errors below.')
    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Add Student',
    })


@require_http_methods(['GET', 'POST'])
def edit_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    form = StudentForm(
        request.POST if request.method == 'POST' else None,
        instance=student,
    )
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_list')
        messages.error(request, 'Please correct the errors below.')
    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Edit Student',
    })


@require_http_methods(['GET', 'POST'])
def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {
        'student': student,
    })
