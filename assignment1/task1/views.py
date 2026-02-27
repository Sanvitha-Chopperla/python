from django.shortcuts import render

def home(request):
    return render(request, 'task1/home.html')

def colleges(request):
    college_list = ["SVEW", "VIT", "BVRICE"]
    return render(request, 'task1/colleges.html', {"colleges": college_list})

def students(request):
    student_list = [
        {"name": "koushi", "branch": "IT", "age": 18},
        {"name": "harshini", "branch": "CSE", "age": 18},
        {"name": "bhashini", "branch": "IT", "age": 9},
        {"name": "sanvitha", "branch": "IT", "age": 20},
    ]
    return render(request, 'task1/students.html', {"students": student_list})
def address(request):
    return render(request, 'task1/address.html')