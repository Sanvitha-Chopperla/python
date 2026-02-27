from django.shortcuts import render
from django.http import HttpResponse
from .forms import SignUpForm
from django.contrib import messages
from .models import Student

def login(request):
    return render(request,"app2/login.html")

def loginverification(request):
    uname=request.POST['name']
    if uname=="":
        print("Sorry")
        return HttpResponse("Sorry")
    else:
        return HttpResponse(uname)
# def signup(request):
#     if request.method=="POST":
#         formdata=SignUpForm(request.POST)
#         if  formdata.is_valid():
#             print(formdata.cleaned_data['name'])
#     else:
#         return HttpResponse("Invalid Form Data")
#     s=SignUpForm()
#     return render(request,"app2/SignUpform.html",{"form":s,})
# # Create your views here.
# def signup(request):
#     if request.method == "POST":
#         formdata = SignUpForm(request.POST)
#         if formdata.is_valid():
#             print(formdata.cleaned_data['name'])    #print(formdata.cleaned_data) we get all data as dictionary
#             return HttpResponse("Signup Successful")
#         else:
#             return HttpResponse("Invalid Form Data")
#     else:
#         formdata = SignUpForm()

    # return render(request, "app2/SignUpForm.html", {"form": formdata})
# def signup(request):
#     if request.method == "POST":
#         form = SignUpForm(request.POST)
#         if form.is_valid():
#             form.save()
#             print(form.cleaned_data['name'])
#             s1=Student.objects.filter(name=form.cleaned_data).exists()   # 
#             print(s1)          #
#             s1=Student(name=form.cleaned_data['name'])  #these two commands are used to store the data in database aswell 
#             s1.save()
#             if s1:
#                 return HttpResponse("Signup Successful")
#             else:
#                 return HttpResponse("No User Found")
#         else:
#             return HttpResponse("Invalid Form Data")
#     else:
#         form = SignUpForm()

#     return render(request, "app2/SignUpForm.html", {"form": form})
def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save()
            return render(request, 'app2/SignUpForm.html', {'form': SignUpForm(), 'student': student})
    else:
        form = SignUpForm()
    return render(request, 'app2/SignUpForm.html', {'form': form})
# from django.shortcuts import render
# from django.http import HttpResponse
# from .forms import personalDetailsForm
# from django.contrib import messages
# from .models import Student
# def home(request):
#     return render(request, 'task/home.html')

# def colleges(request):
#     college_list = ["SVEW", "VIT", "BVRICE"]
#     return render(request, 'task/colleges.html', {"colleges": college_list})

# def students(request):
#     student_list = [
#         {"name": "koushi", "branch": "IT", "age": 18},
#         {"name": "harshini", "branch": "CSE", "age": 18},
#         {"name": "bhashini", "branch": "IT", "age": 9},
#         {"name": "sanvitha", "branch": "IT", "age": 20},
#     ]
#     return render(request, 'task/students.html', {"students": student_list})
# def address(request):
#     return render(request, 'task/address.html')