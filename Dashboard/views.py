from django.shortcuts import render,redirect,get_object_or_404
from .models import Student
from django_daraja.mpesa.core import MpesaClient

# Create your views here.
def dashboard(request):
#"""we create a new variable  known as students which will store all the students from(Student)
# then in the next line we render them in the dashboard from where we shall define in which format they will be displayed"""
    students = Student.objects.all()
    return render(request, 'dashboard.html',{'students':students})

def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        course = request.POST.get('course')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        email = request.POST.get('email')

        Student.objects.create(
            name = name,
            course = course, 
            age = age,
            gender = gender,
            email = email

        )
        return redirect("dashboard")
    return render(request, 'add_student.html')
def delete_student(request,id):
    student = get_object_or_404(Student,id=id)
    student.delete()
    return redirect('dashboard')

def update_student(request,student_id):
    student = get_object_or_404(Student,id=student_id)
    if request.method == "POST":
        student.name = request.POST.get('name')
        student.course = request.POST.get('course')
        student.age = request.POST.get('age')
        student.gender = request.POST.get('gender')
        student.email = request.POST.get('email')
        student.save()
        return redirect('dashboard')
    return render(request, "update_student.html",
                  {'student':student})

def mpesa_pay(request):
    if request.method == "POST":
        try:
            phone = request.POST.get("phone")
            amount = int(request.POST.get("amount"))
            client = MpesaClient()
            account_ref = "Emobilis Tech Institute"
            desc = "School Fees Payment"
            callback_url = "https://darajambili.herokuapp.com/express-payment"
            response = client.stk_push(
                phone,
                amount,
                account_ref,
                desc,
                callback_url
            )
            return render(request, "payment_form.html")
        except Exception as e:
            return render(request, "payment_form.html")
    return render(request, "payment_form.html")
