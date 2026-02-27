from django.db import models
from django.db.models import Q
from datetime import date
# class Student(models.Model):
#     s_id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True,default='abc@gmail.com')
#     p_number = models.CharField(max_length=15)
#     branch = models.CharField(max_length=50)
#     year = models.IntegerField(default=0,blank=False)
#     section = models.CharField(max_length=5)
#     gender = models.CharField(max_length=10)
#     # d0b = models.DateField(blank=False,default=2006-5-27)
#     # gender = models.CharField(max_length=10,default='female')
#     d0b = models.DateField(default=date(2006, 5, 27))
#     doj = models.DateField()
#     cgpa = models.FloatField(default=0.0,null=True)
#     attendance_percentage = models.FloatField(default=0.0,blank=False)
#     is_active = models.BooleanField(default=True)
#     scholarship_status = models.BooleanField(default=False)
#     address = models.TextField(default="")
#     auto_created = models.DateTimeField(auto_now_add=True)

# class department(models.Model):
#     dept_id = models.AutoField(primary_key=True)
#     branch_name = models.CharField(max_length=100)
# class studentdetails(models.Model):
#     dept=models.ForeignKey(department,on_delete=models.CASCADE)
#     student_id=models.AutoField(primary_key=True)
# class College(models.Model):
#     college_id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=200)
#     location = models.CharField(max_length=200)
#     established_year = models.IntegerField()
#     email = models.EmailField(unique=True)

# class Author(models.Model):
#     #author_id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
# class Book(models.Model):
#     #book_id = models.AutoField(primary_key=True)
#     title = models.CharField(max_length=200)
#     author = models.ForeignKey(Author, on_delete=models.CASCADE)

# class Author2(models.Model):
#     author_id = models.AutoField(primary_key=True)
#     name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
# class Book2(models.Model):
#     book_id = models.AutoField(primary_key=True)
#     title = models.CharField(max_length=200)
#     author = models.ForeignKey(Author2, on_delete=models.CASCADE)
# Create your models here.
# class Student(models.Model):

#     # Choices for dropdowns
#     GENDER_CHOICES = [
#         ('male', 'Male'),
#         ('female', 'Female'),
#         ('other', 'Other'),
#     ]

#     DEPT_CHOICES = [
#         ('cse','CSE'),
#         ('ece','ECE'),
#         ('mech','MECH'),
#         ('it','IT'),
#     ]

#     YEAR_CHOICES = [
#         ('1st','1st'),
#         ('2nd','2nd'),
#         ('3rd','3rd'),
#         ('4th','4th'),
#     ]

#     MODE_CHOICES = [
#         ('online','Online'),
#         ('offline','Offline'),
#     ]

#     TECH_CHOICES = [
#         ('python','Python'),
#         ('java','Java'),
#         ('c++','C++'),
#         ('webdev','Web Development'),
#     ]

#     STATE_CHOICES = [
#         ('AndhraPradesh','Andhra Pradesh'),
#         ('Telangana','Telangana'),
#         ('Karnataka','Karnataka'),
#         ('Tamilnadu','Tamil Nadu'),
#     ]

#     # Personal Details
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
#     p_number = models.CharField(max_length=10)
#     dob = models.DateField()  # Forms will automatically render a date input / calendar

#     gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

#     # Academic Details
#     department = models.CharField(max_length=50, choices=DEPT_CHOICES)
#     yostudy = models.CharField(max_length=10, choices=YEAR_CHOICES)
#     rollnumber = models.CharField(max_length=20)

#     # Address Details
#     address = models.TextField()
#     state = models.CharField(max_length=50, choices=STATE_CHOICES)
#     pincode = models.CharField(max_length=6)

#     # Skills and Preferences
#     technical_Skills = models.CharField(max_length=50, choices=TECH_CHOICES)
#     preferred_mode = models.CharField(max_length=20, choices=MODE_CHOICES)

#     # Additional Information
#     resume_upload = models.FileField(upload_to='resumes/')
#     about_yourself = models.TextField()
#     aggree = models.BooleanField(default=False)



#     def __str__(self):
#         return self.name
from django.db import models

# Create your models here.
# class department(models.Model):
#     name = models.CharField(max_length=20)
#     year = models.IntegerField()

class Student(models.Model):

    # Choices for dropdowns
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]

    DEPT_CHOICES = [
        ('cse','CSE'),
        ('ece','ECE'),
        ('mech','MECH'),
        ('it','IT'),
    ]

    YEAR_CHOICES = [
        ('1st','1st'),
        ('2nd','2nd'),
        ('3rd','3rd'),
        ('4th','4th'),
    ]

    MODE_CHOICES = [
        ('online','Online'),
        ('offline','Offline'),
    ]

    TECH_CHOICES = [
        ('python','Python'),
        ('java','Java'),
        ('c++','C++'),
        ('webdev','Web Development'),
    ]

    STATE_CHOICES = [
        ('AndhraPradesh','Andhra Pradesh'),
        ('Telangana','Telangana'),
        ('Karnataka','Karnataka'),
        ('Tamilnadu','Tamil Nadu'),
    ]

    # Personal Details
    name = models.CharField(max_length=100)
    email = models.EmailField()
    p_number = models.CharField(max_length=10)
    dob = models.DateField()  # Forms will automatically render a date input / calendar

    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    # Academic Details
    department = models.CharField(max_length=50, choices=DEPT_CHOICES)
    yostudy = models.CharField(max_length=10, choices=YEAR_CHOICES)
    rollnumber = models.CharField(max_length=20)

    # Address Details
    address = models.TextField()
    state = models.CharField(max_length=50, choices=STATE_CHOICES)
    pincode = models.CharField(max_length=6)

    # Skills and Preferences
    technical_Skills = models.CharField(max_length=50, choices=TECH_CHOICES)
    preferred_mode = models.CharField(max_length=20, choices=MODE_CHOICES)

    # Additional Information
    resume_upload = models.FileField(upload_to='resumes/')
    about_yourself = models.TextField()
    aggree = models.BooleanField(default=False)



    def __str__(self):
        return self.name