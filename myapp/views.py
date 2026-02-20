from django.shortcuts import render, redirect
from .models import Student, Subject, Result
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')  # templates/home.html

def student_list(request):
    return render(request, 'student_list.html')  # templates/student_list.html

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        Student.objects.create(name=name, email=email, phone=phone)
        return redirect('student_list')
    return render(request, 'add_student.html')

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')

# Result CRUD
def result_list(request):
    results = Result.objects.all()
    return render(request, 'result_list.html', {'results': results})

def add_result(request):
    students = Student.objects.all()
    subjects = Subject.objects.all()
    if request.method == 'POST':
        student_id = request.POST['student']
        subject_id = request.POST['subject']
        marks = request.POST['marks']
        Result.objects.create(
            student=Student.objects.get(id=student_id),
            subject=Subject.objects.get(id=subject_id),
            marks=marks
        )
        return redirect('result_list')
    return render(request, 'add_result.html', {'students': students, 'subjects': subjects})