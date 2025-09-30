# from django.shortcuts import render
# from .models import Student
# from django.core.files.storage import FileSystemStorage
# from django.http import HttpResponse
# import datetime

# # Create your views here.

# def index(request):
#     return render(request,'public/index.html')

# def login(request):
#     if 'submit' in request.POST:
#         uname=request.POST['uname']
#         password=request.POST['password']
#         if Login.objects.filter(uname=uname,password=password).exists():
#             s=Login.objects.get(uname=uname,password=password)
#             request.session["lid"]=s.pk
#             lid=request.session.get('lid')
#             if s.user_type == "admin":
#                 request.session['log']="in"
#                 return HttpResponse(f"<script>alert('Welcome Admin');window.location='/admin_home'</script>")
#             elif s.user_type == "teacher":
#                 request.session['log']="in"
#                 q=Teacher.objects.get(LOGIN=lid)
#                 request.session["teacher_id"]=q.pk
#                 return HttpResponse(f"<script>alert('Welcome Teacher');window.location='/teacher_home'</script>")
#         else:
#                 return HttpResponse(f"<script>alert('Username or password incorrect...!');window.location='/login'</script>")
#     return render(request,'public/login.html')

# #----------------------------ADMIN FUNCTIONS-----------------------------------

# def admin_home(request):
#     return render(request,'admin/admin_home.html')

# def admin_manage_notification(request):
#     data = Notification.objects.all()
#     if 'submit' in request.POST:
#         notification = request.POST['notification']
#         q = Notification(notification=notification)
#         q.save()
#         return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_notification'</script>")
#     return render(request,'admin/admin_manage_notification.html', {'data': data})

# def admin_edit_notification(request,id):
#     data = Notification.objects.all()
#     s = Notification.objects.get(id=id)
#     if 'submit' in request.POST:
#         notification = request.POST['notification']
#         s.notification=notification
#         s.save()
#         return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_notification'</script>")
#     return render(request,'admin/admin_manage_notification.html', {'data': data, 's': s})

# def admin_delete_notification(request,id):
#     Notification.objects.get(id=id).delete()
#     return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_notification'</script>")

# def admin_manage_department(request):
#     data = Department.objects.all()
#     if 'submit' in request.POST:
#         department = request.POST['department']
#         q = Department(department=department)
#         q.save()
#         return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_department'</script>")
#     return render(request,'admin/admin_manage_department.html', {'data': data})

# def admin_edit_department(request,id):
#     data = Department.objects.all()
#     s = Department.objects.get(id=id)
#     if 'submit' in request.POST:
#         department = request.POST['department']
#         s.department=department
#         s.save()
#         return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_department'</script>")
#     return render(request,'admin/admin_manage_department.html', {'data': data, 's': s})

# def admin_delete_department(request,id):
#     Department.objects.get(id=id).delete()
#     return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_department'</script>")

# def admin_manage_course(request):
#     data = Course.objects.all()
#     data1 = Department.objects.all()
#     if 'submit' in request.POST:
#         course = request.POST['course']
#         department = request.POST['department']
#         q = Course(course_name=course, DEPARTMENT_id=department)
#         q.save()
#         return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_course'</script>")
#     return render(request,'admin/admin_manage_course.html', {'data': data, 'data1': data1})

# def admin_edit_department(request,id):
#     data = Course.objects.all()
#     data1 = Department.objects.all()
#     s = Course.objects.get(id=id)
#     if 'submit' in request.POST:
#         course = request.POST['course']
#         department = request.POST['department']
#         s.DEPARTMENT_id=department
#         s.course_name=course
#         s.save()
#         return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_course'</script>")
#     return render(request,'admin/admin_manage_course.html', {'data': data, 'data1': data1, 's': s})

# def admin_delete_course(request,id):
#     Course.objects.get(id=id).delete()
#     return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_course'</script>")

# def admin_manage_hall(request):
#     data = Hall.objects.all()
#     if 'submit' in request.POST:
#         name = request.POST['name']
#         location = request.POST['location']
#         q = Hall(name=name, location=location)
#         q.save()
#         return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_hall'</script>")
#     return render(request,'admin/admin_manage_hall.html', {'data': data})

# def admin_edit_hall(request,id):
#     data = Hall.objects.all()
#     s = Hall.objects.get(id=id)
#     if 'submit' in request.POST:
#         name = request.POST['name']
#         location = request.POST['location']
#         s.name=name
#         s.location=location
#         s.save()
#         return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_hall'</script>")
#     return render(request,'admin/admin_manage_hall.html', {'data': data, 's': s})

# def admin_delete_hall(request,id):
#     Hall.objects.get(id=id).delete()
#     return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_hall'</script>")

# def admin_manage_teacher(request):
#     data = Teacher.objects.all()
#     data1 = Department.objects.all()
#     if 'submit' in request.POST:
#         name = request.POST['name']
#         username = request.POST['username']
#         password = request.POST['password']
#         email = request.POST['email']
#         phone = request.POST['phone']
#         place = request.POST['place']
#         pin = request.POST['pin']
#         post = request.POST['post']
#         exp = request.POST['exp']
#         department = request.POST['department']
#         obj=Login(uname=username,password=password,user_type='teacher')
#         obj.save()   
#         obj1=Teacher(name=name,email=email,phone=phone,place=place,pin=pin,post=post,experience=exp,DEPARTMENT_id=department,LOGIN_id=obj.pk)
#         obj1.save()
#         return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_teacher'</script>")
#     return render(request,'admin/admin_manage_teacher.html', {'data': data, 'data1': data1})

# def admin_edit_teacher(request,id):
#     data = Teacher.objects.all()
#     data1 = Department.objects.all()
#     s = Teacher.objects.get(id=id)
#     if 'submit' in request.POST:
#         name = request.POST['name']
#         email = request.POST['email']
#         phone = request.POST['phone']
#         place = request.POST['place']
#         pin = request.POST['pin']
#         post = request.POST['post']
#         exp = request.POST['exp']
#         department = request.POST['department']
#         s.name=name
#         s.email=email
#         s.phone=phone
#         s.place=place
#         s.pin=pin
#         s.post=post
#         s.experience=exp
#         s.DEPARTMENT_id=department
#         s.save()
#         return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_teacher'</script>")
#     return render(request,'admin/admin_manage_teacher.html', {'data': data, 'data1': data1, 's': s})

# def admin_delete_teacher(request,id):
#     Login.objects.get(id=id).delete()
#     # Teacher.objects.get(LOGIN_id=id).delete()
#     return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_teacher'</script>")

# def admin_manage_student(request):
#     data = Student.objects.all()
#     data1 = Course.objects.all()
#     if 'submit' in request.POST:
#         name = request.POST['name']
#         username = request.POST['username']
#         password = request.POST['password']
#         email = request.POST['email']
#         phone = request.POST['phone']
#         place = request.POST['place']
#         pin = request.POST['pin']
#         post = request.POST['post']
#         course = request.POST['course']
#         photo = request.FILES['photo']
#         import datetime
#         date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
#         fs=FileSystemStorage()
#         fp = fs.save(date,photo)
#         obj=Login(uname=username,password=password,user_type='student')
#         obj.save()   
#         obj1=Student(name=name,email=email,phone=phone,place=place,pin=pin,post=post,COURSE_id=course,LOGIN_id=obj.pk,photo=fs.url(fp))
#         obj1.save()
#         return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_student'</script>")
#     return render(request,'admin/admin_manage_student.html', {'data': data, 'data1': data1})

# def admin_edit_student(request,id):
#     data = Student.objects.all()
#     data1 = Course.objects.all()
#     s = Student.objects.get(id=id)
#     if 'submit' in request.POST:
#         name = request.POST['name']
#         email = request.POST['email']
#         phone = request.POST['phone']
#         place = request.POST['place']
#         pin = request.POST['pin']
#         post = request.POST['post']
#         course = request.POST['course']
#         if 'photo' in request.FILES:
#             photo = request.FILES['photo']
#             import datetime
#             date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
#             fs=FileSystemStorage()
#             fp = fs.save(date,photo)
#             s.photo=fs.url(fp)
#         s.name=name
#         s.email=email
#         s.phone=phone
#         s.place=place
#         s.pin=pin
#         s.post=post
#         s.COURSE_id=course
#         s.save()
#         return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_student'</script>")
#     return render(request,'admin/admin_manage_student.html', {'data': data, 'data1': data1, 's': s})

# def admin_delete_student(request,id):
#     Login.objects.get(id=id).delete()
#     # Student.objects.get(LOGIN_id=id).delete()
#     return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_student'</script>")

# def admin_view_hall_request(request):
#     data = Hall_request.objects.all()
#     return render(request,'admin/admin_view_hall_request.html', {'data': data})

# def admin_accept_hall_req(request,id):
#     q = Hall_request.objects.get(id=id)
#     q.status='accepted'
#     q.save()
#     return HttpResponse(f"<script>alert('Accepted...!');window.location='/admin_view_hall_request'</script>")

# def admin_reject_hall_req(request,id):
#     q = Hall_request.objects.get(id=id)
#     q.status='rejected'
#     q.save()
#     return HttpResponse(f"<script>alert('Rejected...!');window.location='/admin_view_hall_request'</script>")

# #----------------------------TEACHER FUNCTIONS-----------------------------------

# def teacher_home(request):
#     return render(request,'teacher/teacher_home.html')

# def teacher_view_notification(request):
#     data = Notification.objects.all()
#     return render(request,'teacher/teacher_view_notification.html', {'data':data})

# def teacher_view_hall(request):
#     data = Hall.objects.all()
#     return render(request,'teacher/teacher_view_hall.html', {'data': data})

# def teacher_view_profile(request):
#     data = Teacher.objects.get(id=request.session["teacher_id"])
#     return render(request,'teacher/teacher_view_profile.html', {'data': data})

# def teacher_book_hall(request,id):
#     q = Hall_request(TEACHER_id=request.session["teacher_id"],HALL_id=id,status='pending')
#     q.save()
#     return HttpResponse(f"<script>alert('Booked...!');window.location='/teacher_view_hall'</script>")

# def teacher_view_hall_request(request):
#     data = Hall_request.objects.filter(TEACHER_id=request.session["teacher_id"])
#     return render(request,'teacher/teacher_view_hall _request.html', {'data': data})

# def teacher_edit_profile(request):
#     s = Teacher.objects.get(id=request.session["teacher_id"])
#     if 'submit' in request.POST:
#         name = request.POST['name']
#         email = request.POST['email']
#         phone = request.POST['phone']
#         place = request.POST['place']
#         pin = request.POST['pin']
#         post = request.POST['post']
#         exp = request.POST['exp']
#         s.name=name
#         s.email=email
#         s.phone=phone
#         s.place=place
#         s.pin=pin
#         s.post=post
#         s.experience=exp
#         s.save()
#         return HttpResponse(f"<script>alert('Updated...!');window.location='/teacher_view_profile'</script>")