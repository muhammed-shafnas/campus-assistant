from django.db import models


# Create your models here.

class Login(models.Model):
    uname=models.CharField(max_length=200)
    password=models.CharField(max_length=200)
    user_type=models.CharField(max_length=200)

class Notification(models.Model):
    notification=models.CharField(max_length=200)
    date=models.DateField(auto_now=True)
    type_user=models.CharField(max_length=200)


    


    
   
    


class Department(models.Model):
    department=models.CharField(max_length=200)
    date=models.DateField(auto_now=True)
    

class Course(models.Model):
    DEPARTMENT=models.ForeignKey(Department, on_delete=models.CASCADE)
    course_name=models.CharField(max_length=200)

class Hall(models.Model):
    name=models.CharField(max_length=200)
    
    capacity=models.CharField(max_length=200)
    
    photo=models.CharField(max_length=2000)


class Teacher(models.Model):
    LOGIN=models.ForeignKey(Login, on_delete=models.CASCADE)
    DEPARTMENT=models.ForeignKey(Department, on_delete=models.CASCADE)
    name=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    phone=models.CharField(max_length=200) 
    place=models.CharField(max_length=200)
    pin=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    experience=models.CharField(max_length=200)
    gender=models.CharField(max_length=200)

class Student(models.Model):
    LOGIN=models.ForeignKey(Login, on_delete=models.CASCADE)
    COURSE=models.ForeignKey(Course, on_delete=models.CASCADE)
    name=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    phone=models.CharField(max_length=200) 
    place=models.CharField(max_length=200)
    pin=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    photo=models.CharField(max_length=2000)
    gender=models.CharField(max_length=200)

class Hall_request(models.Model):
    TEACHER=models.ForeignKey(Teacher, on_delete=models.CASCADE)
    HALL=models.ForeignKey(Hall, on_delete=models.CASCADE)
    status=models.CharField(max_length=200)
    date=models.DateField()
    Stime=models.TimeField()
    Etime=models.TimeField()
    remarks=models.CharField(max_length=300)



# class Lost(models.Model):
#     USER=models.ForeignKey(Student, on_delete=models.CASCADE)
#     object=models.CharField(max_length=200)
#     photo=models.CharField(max_length=2000)
#     status=models.CharField(max_length=200, default='pending')
#     date=models.DateField(auto_now=True)

class Lost(models.Model):
    USER=models.ForeignKey(Student, on_delete=models.CASCADE)
    object=models.CharField(max_length=200)
    photo=models.CharField(max_length=2000)
    status=models.CharField(max_length=200,)
    date=models.DateField(auto_now=True)
    location=models.CharField(max_length=200)
    description=models.CharField(max_length=200)
    department=models.CharField(max_length=200)
    approval_status=models.CharField(max_length=200)
   



class Found(models.Model):
    name=models.CharField(max_length=200)
    mobile=models.CharField(max_length=200)
    found_date=models.DateField()
    email=models.CharField(max_length=200)
    location=models.CharField(max_length=200)
    department=models.CharField(max_length=200)
    LOST=models.ForeignKey(Lost,on_delete=models.CASCADE)
    under_review=models.CharField(max_length=200)