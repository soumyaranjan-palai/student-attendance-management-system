from django.shortcuts import render, redirect
from django.utils import timezone
from .models import Student, Attendance

def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})


def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        roll = request.POST.get('roll_number')
        email = request.POST.get('email')
        department = request.POST.get('department')

        Student.objects.create(
            name=name,
            roll_number=roll,
            email=email,
            department=department
        )

        return redirect('home')

    return render(request, 'add_student.html')

def mark_attendance(request, student_id):
    student = Student.objects.get(id=student_id)

    Attendance.objects.create(
        student=student,
        date=timezone.now().date(),
        status=True
    )

    return redirect('home')

def attendance_list(request):
    attendance_records = Attendance.objects.all().order_by('-date')
    return render(request, 'attendance_list.html', {'records': attendance_records})