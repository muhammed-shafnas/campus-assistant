import base64
import datetime
from datetime import datetime, time,date
import json
from django.shortcuts import render
from .models import *
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse

# Create your views here.

def index(request):
    return render(request,'public/index.html')

def login(request): 
    if 'submit' in request.POST:
        uname=request.POST['uname']
        password=request.POST['password']
        if Login.objects.filter(uname=uname,password=password).exists():
            s=Login.objects.get(uname=uname,password=password)
            request.session["lid"]=s.pk
            lid=request.session.get('lid')
            if s.user_type == "admin":
                request.session['log']="in"
                return HttpResponse(f"<script>alert('Welcome Admin');window.location='/admin_home'</script>")
            elif s.user_type == "teacher":
                request.session['log']="in"
                q=Teacher.objects.get(LOGIN=lid)
                request.session["teacher_id"]=q.pk
                return HttpResponse(f"<script>alert('Welcome Teacher');window.location='/teacher_home'</script>")
            elif s.user_type == "student":
                request.session['log']="in"
                q=Student.objects.get(LOGIN=lid)
                request.session["student_id"]=q.pk
                return HttpResponse(f"<script>alert('Welcome Student');window.location='/student_home'</script>")
        else:
                return HttpResponse(f"<script>alert('Username or password incorrect...!');window.location='/login'</script>")
    return render(request,'public/login.html')

#----------------------------ADMIN FUNCTIONS-----------------------------------

def admin_home(request):
    return render(request,'admin/admin_home.html')

def admin_manage_notification(request):
    data = Notification.objects.all()
    if 'submit' in request.POST:
        notification = request.POST['notification']
        type_user=request.POST['target_user']
        q = Notification(notification=notification,type_user=type_user)
        q.save()
        return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_notification'</script>")
    return render(request,'admin/admin_manage_notification.html', {'data': data})

def admin_edit_notification(request,id):
    data = Notification.objects.all()
    s = Notification.objects.get(id=id)
    if 'submit' in request.POST:
        notification = request.POST['notification']
        s.notification=notification
        s.save()
        return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_notification'</script>")
    return render(request,'admin/admin_manage_notification.html', {'data': data, 's': s})

def admin_delete_notification(request,id):
    Notification.objects.get(id=id).delete()
    return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_notification'</script>")

def admin_manage_department(request):
    data = Department.objects.all()
    if 'submit' in request.POST:
        department = request.POST['department']
        q = Department(department=department)
        q.save()
        return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_department'</script>")
    return render(request,'admin/admin_manage_department.html', {'data': data})

def admin_edit_department(request,id):
    data = Department.objects.all()
    s = Department.objects.get(id=id)
    if 'submit' in request.POST:
        department = request.POST['department']
        s.department=department
        s.save()
        return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_department'</script>")
    return render(request,'admin/admin_manage_department.html', {'data': data, 's': s})

def admin_delete_department(request,id):
    Department.objects.get(id=id).delete()
    return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_department'</script>")

def admin_manage_course(request):
    data = Course.objects.all()
    data1 = Department.objects.all()
    if 'submit' in request.POST:
        course = request.POST['course']
        department = request.POST['department']
        q = Course(course_name=course, DEPARTMENT_id=department)
        q.save()
        return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_department'</script>")
    return render(request,'admin/admin_manage_course.html', {'data': data, 'data1': data1})

def admin_edit_course(request,id):
    data = Course.objects.all()
    data1 = Department.objects.distinct()
    s = Course.objects.get(id=id)
    if 'submit' in request.POST:
        course = request.POST['course']
        department = request.POST['department']
        s.DEPARTMENT_id=department
        s.course_name=course
        s.save()
        return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_course'</script>")
    return render(request,'admin/admin_manage_course.html', {'data': data, 'data1': data1, 's': s})

def admin_delete_course(request,id):
    Course.objects.get(id=id).delete()
    return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_course'</script>")

def admin_manage_hall(request):
    data = Hall.objects.all()
    if 'submit' in request.POST:
        name = request.POST['name']
       
        capacity=request.POST['capacity']
       
        photo=request.FILES.get('photo')

        import datetime
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs=FileSystemStorage()
        fp = fs.save(date,photo)
    
        
        q = Hall(name=name,capacity=capacity,photo=fs.url(fp))
        q.save()
        return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_hall'</script>")
    return render(request,'admin/admin_manage_hall.html', {'data': data})

def admin_edit_hall(request,id):
    data = Hall.objects.all()
    data1=Hall.objects.distinct()
    s = Hall.objects.get(id=id)
    if 'submit' in request.POST:
        name = request.POST['name']
        
        capacity=request.POST['capacity']
        
        if 'photo' in request.FILES:
            photo = request.FILES['photo']
            import datetime
            date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
            fs=FileSystemStorage()
            fp = fs.save(date,photo)
            s.photo=fs.url(fp)
        s.name=name
        
        s.capacity=capacity
        s.save()
        return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_hall'</script>")
    return render(request,'admin/admin_manage_hall.html', {'data': data, 's': s,'data1':data1})

def admin_delete_hall(request,id):
    Hall.objects.get(id=id).delete()
    return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_hall'</script>")

def admin_manage_teacher(request):
    data = Teacher.objects.all()
    data1 = Department.objects.all()
    if 'submit' in request.POST:
        name = request.POST['name']
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']
        gender=request.POST['gender']
        phone = request.POST['phone']
        place = request.POST['place']
        pin = request.POST['pin']
        post = request.POST['post']
        exp = request.POST['exp']
        department = request.POST['department']
        obj=Login(uname=username,password=password,user_type='teacher')
        obj.save()   
        obj1=Teacher(name=name,email=email,gender=gender,phone=phone,place=place,pin=pin,post=post,experience=exp,DEPARTMENT_id=department,LOGIN_id=obj.pk)
        obj1.save()
        return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_teacher'</script>")
    return render(request,'admin/admin_manage_teacher.html', {'data': data, 'data1': data1})

def admin_edit_teacher(request,id):
    data = Teacher.objects.all()
    data1 = Department.objects.all()
    s = Teacher.objects.get(id=id)
    if 'submit' in request.POST:
        name = request.POST['name']
        email = request.POST['email']
        gender=request.POST['gender']
        phone = request.POST['phone']
        place = request.POST['place']
        pin = request.POST['pin']
        post = request.POST['post']
        exp = request.POST['exp']
        department = request.POST['department']
        s.name=name
        s.email=email
        s.gender=gender
        s.phone=phone
        s.place=place
        s.pin=pin
        s.post=post
        s.experience=exp
        s.DEPARTMENT_id=department
        s.save()
        return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_teacher'</script>")
    return render(request,'admin/admin_manage_teacher.html', {'data': data, 'data1': data1, 's': s})

def admin_delete_teacher(request,id):
    Login.objects.get(id=id).delete()
    # Teacher.objects.get(LOGIN_id=id).delete()
    return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_teacher'</script>")

def admin_manage_student(request):
    data = Student.objects.all()
    data1 = Course.objects.all()
    if 'submit' in request.POST:
        name = request.POST['name']
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']
        gender=request.POST['gender']
        phone = request.POST['phone']
        place = request.POST['place']
        pin = request.POST['pin']
        post = request.POST['post']
        course = request.POST['course']
        photo = request.FILES['photo']
        import datetime
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs=FileSystemStorage()
        fp = fs.save(date,photo)
        obj=Login(uname=username,password=password,user_type='student')
        obj.save()   
        obj1=Student(name=name,email=email,gender=gender,phone=phone,place=place,pin=pin,post=post,COURSE_id=course,LOGIN_id=obj.pk,photo=fs.url(fp))
        obj1.save()
        return HttpResponse(f"<script>alert('Success...!');window.location='/admin_manage_student'</script>")
    return render(request,'admin/admin_manage_student.html', {'data': data, 'data1': data1})

def admin_edit_student(request,id):
    data = Student.objects.all()
    data1 = Course.objects.all()
    s = Student.objects.get(id=id)
    if 'submit' in request.POST:
        name = request.POST['name']
        email = request.POST['email']
        gender=request.POST['gender']
        phone = request.POST['phone']
        place = request.POST['place']
        pin = request.POST['pin']
        post = request.POST['post']
        course = request.POST['course']
        if 'photo' in request.FILES:
            photo = request.FILES['photo']
            import datetime
            date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
            fs=FileSystemStorage()
            fp = fs.save(date,photo)
            s.photo=fs.url(fp)
        s.name=name
        s.email=email
        s.gender=gender
        s.phone=phone
        s.place=place
        s.pin=pin
        s.post=post
        s.COURSE_id=course
        s.save()
        return HttpResponse(f"<script>alert('Updated...!');window.location='/admin_manage_student'</script>")
    return render(request,'admin/admin_manage_student.html', {'data': data, 'data1': data1, 's': s})

def admin_delete_student(request,id):
    Login.objects.get(id=id).delete()
    # Student.objects.get(LOGIN_id=id).delete()
    return HttpResponse(f"<script>alert('Deleted...!');window.location='/admin_manage_student'</script>")

def admin_view_hall_request(request):
    data = Hall_request.objects.all()
    return render(request,'admin/admin_view_hall_request.html', {'data': data})

def admin_manage_lost(request,id):
    data=Lost.objects.get(id=id)
    return render(request,'admin/admin_manage_lost.html',{'data':data})

def admin_approve_lost(request,id):
    s=Lost.objects.get(id=id)
    s.approval_status='approved'
    s.save()
    return HttpResponse(f"<script>alert('Approved...!');window.location='/admin_view_lost'</script>")

def admin_verify_found(request):
    data=Lost.objects.all()
    return render(request,'admin/admin_verify_found.html',{'data':data})

def admin_found_more(request,id):
    i=Found.objects.filter(LOST_id=id)
    
    return render(request,'admin/admin_found_more.html',{'i':i})

def admin_verified_found(request,id):
    data=Found.objects.get(id=id)
    ob=Lost.objects.get(id=data.LOST_id)
    ob.status='found'
    
    data.under_review='found'
    ob.save()
    data.save()
    return HttpResponse(f"<script>alert('Verified...!');window.location='/admin_verify_found'</script>")

def admin_reject_found(request,id):
    data=Found.objects.get(id=id)
    
    data.under_review='false'
    data.save()
    return HttpResponse(f"<script>alert('Rejected...!');window.location='/admin_verify_found'</script>")
    

def admin_disapprove_lost(request,id):
    s=Lost.objects.get(id=id)
    s.approval_status='disapproved'
    s.save()
    return HttpResponse(f"<script>alert('Disapproved...!');window.location='/admin_view_lost'</script>")
    


# View to show the page to give remarks
def give_remarks(request, request_id):
    hall_request = Hall_request.objects.get(id=request_id)


    # Ensure we can only give remarks for rejected requests
    # Redirect if it's not rejected

    
    if 'submit' in request.POST:
        remarks= request.POST['remarks']
        hall_request.remarks=remarks
        hall_request.save()
        return HttpResponse("<script>alert('Updated...!');window.location='/admin_view_hall_request'</script>")
    return render(request, 'admin/admin_give_remarks.html', {'hall_request': hall_request})


def admin_accept_hall_req(request,id):
    q = Hall_request.objects.get(id=id)
    q.status='accepted'
    q.save()
    return HttpResponse(f"<script>alert('Accepted...!');window.location='/admin_view_hall_request'</script>")

def admin_reject_hall_req(request,id):
    q = Hall_request.objects.get(id=id)
    q.status='rejected'
    q.save()
    return HttpResponse(f"<script>alert('Rejected...!');window.location='/admin_view_hall_request'</script>")



def admin_view_lost(request):
    data = Lost.objects.all()
    return render(request,'admin/admin_view_lost.html', {'data': data})

#----------------------------TEACHER FUNCTIONS-----------------------------------

def teacher_home(request):
    return render(request,'teacher/teacher_home.html')

def teacher_view_notification(request):
    data = Notification.objects.all()
    return render(request,'teacher/teacher_view_notification.html', {'data':data})

def teacher_view_hall(request):
    data = Hall.objects.all()
    return render(request,'teacher/teacher_view_hall.html', {'data': data})



def teacher_view_profile(request):
    data = Teacher.objects.get(id=request.session["teacher_id"])
    return render(request,'teacher/teacher_view_profile.html', {'data': data})
from django.db.models import Q
from datetime import date
from .models import Hall, Hall_request, Teacher  # Adjust based on your models

def teacher_book_hall_1(request, id):
    data = Hall.objects.filter(id=id)

    if 'submit' in request.POST:
        date_input = request.POST['date']
        Stime = request.POST.get('Stime')
        Etime = request.POST.get('Etime')
        teacher_id = request.session["teacher_id"]

        if Stime >= Etime:
            return HttpResponse("<script>alert('End time must be after start time!');window.location='/teacher_view_hall'</script>")

        # Check if selected hall is booked
        hall_already_booked = Hall_request.objects.filter(
            HALL_id=id,
            date=date_input,
            status='accepted',
            Stime__lt=Etime,
            Etime__gt=Stime
        ).exists()

        if hall_already_booked:
            # Suggest available halls
            available_halls = Hall.objects.exclude(
                hall_request__date=date_input,
                hall_request__status='accepted',
                hall_request__Stime__lt=Etime,
                hall_request__Etime__gt=Stime
            ).distinct()

            return render(request, 'teacher/hall_conflict_suggestions.html', {
                'message': 'Selected hall is booked for that time.',
                'available_halls': available_halls,
                'selected_date': date_input,
                'selected_start': Stime,
                'selected_end': Etime,
            })

        # Check if teacher has overlapping booking
        overlapping_booking = Hall_request.objects.filter(
            TEACHER_id=teacher_id,
            date=date_input,
            Stime__lt=Etime,
            Etime__gt=Stime
        ).exists()

        if overlapping_booking:
            return HttpResponse("<script>alert('You already have a booking that overlaps with this time!');window.location='/teacher_view_hall'</script>")

        # Save the booking
        Hall_request.objects.create(
            TEACHER_id=teacher_id,
            HALL_id=id,
            status='pending',
            date=date_input,
            Stime=Stime,
            Etime=Etime
        )

        return HttpResponse("<script>alert('Booking request sent successfully!');window.location='/teacher_view_hall'</script>")

    today = date.today().isoformat()
    return render(request, 'teacher/teacher_book_hall_1.html', {'today': today, 'data': data})






def teacher_book_hall(request,id):
    q = Hall_request(TEACHER_id=request.session["teacher_id"],HALL_id=id,status='pending')
    q.save()
    return HttpResponse(f"<script>alert('Booked...!');window.location='/teacher_view_hall_request'</script>")

def teacher_view_hall_request(request):
    data = Hall_request.objects.filter(TEACHER_id=request.session["teacher_id"])
    return render(request,'teacher/teacher_view_hall _request.html', {'data': data})

from django.contrib.auth.hashers import make_password  # Only needed if using hashed passwords

from django.http import HttpResponse
from django.shortcuts import render
from .models import Teacher, Login

def teacher_edit_profile(request):
    # Retrieve the teacher object
    s = Teacher.objects.get(id=request.session["teacher_id"])

    # Access related Login object via the 'login' field
    d = s.LOGIN  # Assuming that Teacher has a 'login' field which is a OneToOne relationship to Login

    if 'submit' in request.POST:
        # Update Teacher details
        s.name = request.POST['name']
        s.email = request.POST['email']
        s.phone = request.POST['phone']
        s.place = request.POST['place']
        s.pin = request.POST['pin']
        s.post = request.POST['post']
        s.experience = request.POST['experience']
        
        # Update Login details (username and password)
        d.uname = request.POST['username']
        d.password = request.POST['password']  # Storing the password as plain text (not recommended)

        # Save both Teacher and Login objects
        s.save()
        d.save()

        # Redirect or success message
        return HttpResponse("<script>alert('Profile Updated!');window.location='/teacher_view_profile'</script>")

    return render(request, 'teacher/teacher_edit_profile.html', {'s': s, 'd': d})





#----------------------------student-----------------------------------
def student_home(request):
    return render(request,'student/student_home.html')

    

def student_view_notification(request):
    data = Notification.objects.all()
    return render(request,'student/student_view_notification.html', {'data':data})

def student_lost(request):
    s=Student.objects.get(id=request.session['student_id'])
    data = Lost.objects.all()
   
   
    if 'submit' in request.POST:
        name = request.POST['item_name']
        date_input=request.POST['date']
        description = request.POST['description']
        location = request.POST['location']
        department = request.POST.get('department') 

        photo = request.FILES['photo']
        import datetime
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs=FileSystemStorage()
        fp = fs.save(date,photo)
        obj=Lost(USER=s,object=name,date=date_input,description=description,location=location,department=department,photo=fs.url(fp),approval_status='pending',status='lost')
        obj.save()   
       

    # today = date.today().isoformat()
        return HttpResponse(f"<script>alert('Success...!');window.location='/student_lost'</script>")
    return render(request,'student/student_lost.html',{'s':s,'data':data})

def student_my_lost(request):
    data=Lost.objects.all()
    return render(request,'student/student_my_lost.html',{'data':data})

def student_report_found(request,id): 
    sp=Student.objects.get(id=request.session['student_id'])
    s=id
    ob=Lost.objects.get(id=s)
   
    data = Found.objects.all()
   
    if 'submit' in request.POST:
        name = request.POST['reporter_name']
        date_input=request.POST['date']
        email= request.POST['reporter_email']
        mobile=request.POST['reporter_mobile']
        location = request.POST['location']
        department = request.POST.get('department') 


        ob.under_review='true'
        ob.save()
        

       
        obj=Found(LOST_id=s,name=name,found_date=date_input,mobile=mobile,location=location,department=department,email=email,under_review='true')
        obj.save()   
       

    # today = date.today().isoformat()
        return HttpResponse(f"<script>alert('Success...!');window.location='/student_my_lost'</script>")
    return render(request,'student/student_report_found.html',{'sp':sp})

def student_lost_details(request,id):
    
    data=Lost.objects.get(id=id)
    return render(request,'student/student_lost_details.html',{'data':data})

def student_edit_profile(request):
    s=Student.objects.get(id=request.session['student_id'])
    d = s.LOGIN  # Assuming that Teacher has a 'login' field which is a OneToOne relationship to Login

    if 'submit' in request.POST:
        # Update Teacher details
        s.name = request.POST['name']
        s.email = request.POST['email']
        s.phone = request.POST['phone']
        s.place = request.POST['place']
        s.pin = request.POST['pin']
        s.post = request.POST['post']
        
        
        # Update Login details (username and password)
        d.uname = request.POST['username']
        d.password = request.POST['password']  # Storing the password as plain text (not recommended)

        # Save both Teacher and Login objects
        s.save()
        d.save()

        # Redirect or success message
        return HttpResponse("<script>alert('Profile Updated!');window.location='/student_view_profile'</script>")

    return render(request, 'student/student_edit_profile.html', {'s': s, 'd': d})



def student_view_profile(request):
    data = Student.objects.get(id=request.session["student_id"])
    return render(request,'student/student_view_profile.html', {'data': data})
#----------------------------ANDROID-----------------------------------

def and_login(request):
    uname = request.POST['uname']
    password = request.POST['password'] 
    if Login.objects.filter(uname=uname, password=password).exists():
        qa = Login.objects.get(uname=uname, password=password)
        lid = qa.pk
        if qa.user_type == 'student':
            try:
                qd = Student.objects.get(LOGIN_id=lid)
                uid = qd.pk
                return JsonResponse({'status': 'ok', 'lid': lid, 'uid': uid, 'user_type': 'user'})
            except Student.DoesNotExist:
                return JsonResponse({'status': 'no'})       
        else:
            return JsonResponse({'status':'no'})      
    else:
        print("Login failed.")
        return JsonResponse({'status':'no'})

def view_profile(request):
    uid = request.POST['uid']
    data = []
    d = Student.objects.get(id=uid)
    data.append({'fname': d.name, 'email':d.email, 'phone':d.phone, 'place':d.place, 'pin':d.pin, 'post':d.post, 'photo':d.photo})
    print(data)
    return JsonResponse({'status':'ok', 'data': data})

def edit_profile(request):
    uid = request.POST['uid']
    data = []
    d = Student.objects.get(id=uid)
    data.append({'name': d.name, 'email':d.email, 'phone':d.phone, 'place':d.place, 'pin':d.pin, 'post':d.post, 'photo':d.photo})
    print(data)
    return JsonResponse({'status':'ok', 'data': data})

def update_profile(request):
    uid = request.POST['uid']
    name = request.POST['name']
    email = request.POST['email']
    place = request.POST['place']
    phone = request.POST['phone']
    pin = request.POST['pin']
    post = request.POST['post']
    photo = request.POST['photo']

    data = []
    d = Student.objects.get(id=uid)

    if photo == "no":    
        d.name = name
        d.email = email
        d.place = place
        d.phone = phone
        d.pin = pin
        d.post = post
    else:
        timestr = datetime.time.strftime("%Y%m%d%H%M%S")
        print(timestr)
        a = base64.b64decode(photo)
        fh = open("C:\\Users\\npr\\Desktop\\campus_assistance_final\\campus_assistance\\media\\"+timestr+".jpg",'wb')
        path="/media/" + timestr + ".jpg"
        fh.write(a)
        fh.close()
        d.name = name
        d.email = email
        d.place = place
        d.phone = phone
        d.pin = pin
        d.post = post
        d.photo = path
    d.save()
    data.append({'name': d.name, 'email':d.email, 'phone':d.phone, 'place':d.place, 'pin':d.pin, 'post':d.post, 'photo':d.photo})
    return JsonResponse({'status':'ok', 'data': data})

def android_view_notification(request):
    items = Notification.objects.all()
    data = []
    for i in items:
        data.append({'id': i.id, 'notification': i.notification})
    return JsonResponse({'status':'ok', 'data': data})



import base64
import datetime
from django.http import JsonResponse
from .models import Lost

def and_add_lost(request):
    uid = request.POST['uid']
    object = request.POST['object']
    photo = request.POST['photo']

    timestr = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    print(timestr)
    a = base64.b64decode(photo)
    
    fh = open("C:\\Users\\npr\\Desktop\\campus_assistance_final\\campus_assistance\\media\\" + timestr + ".jpg", 'wb')
    path = "/media/" + timestr + ".jpg"
    fh.write(a)
    fh.close()

    m = Lost(USER_id=uid, object=object, photo=path)
    m.save()

    return JsonResponse({'status': 'ok'})

def and_view_lost(request):
    # uid = request.POST['uid']
    items = Lost.objects.all()
    data = []
    for i in items:
        data.append({'id': i.id, 'object': i.object, 'photo': i.photo, 'status': i.status})
    return JsonResponse({'status':'ok', 'data': data})

def and_found_lost(request):
    cid = request.POST['cid']
    Lost.objects.filter(id=cid).update(status='found')
    return JsonResponse({'status': 'ok'})



from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Department, Course, Teacher, Lost

@csrf_exempt
def chatbot_handler(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_input = data.get('message', '').lower()

        # Greet the user
        if any(greet in user_input for greet in ["hi", "hello", "hey"]):
            return JsonResponse({"response": "Hi! How can I help you today?"})

        elif "department" in user_input or "departments" in user_input:
            departments = list(Department.objects.values_list('department', flat=True))
            if departments:
                return JsonResponse({"response": "Departments: " + ", ".join(departments)})
            else:
                return JsonResponse({"response": "No departments found."})

        elif "course" in user_input or "courses" in user_input:
            courses = list(Course.objects.values_list('course_name', flat=True))
            if courses:
                return JsonResponse({"response": "Courses: " + ", ".join(courses)})
            else:
                return JsonResponse({"response": "No courses found."})

        elif "teacher" in user_input or "faculty" in user_input or "facultys" in user_input or "teachers" in user_input:
            teachers = Teacher.objects.all()
            if teachers:
                data = [f"{t.name} ({t.email})" for t in teachers]
                return JsonResponse({"response": "Teachers:\n" + "\n".join(data)})
            else:
                return JsonResponse({"response": "No teachers found."})

        elif "lost" in user_input:
            lost_items = Lost.objects.filter(status='pending')
            if lost_items:
                data = [f"{item.object}" for item in lost_items]
                return JsonResponse({"response": "Pending Lost Items: " + ", ".join(data)})
            else:
                return JsonResponse({"response": "No lost items currently."})

        elif "thanks" in user_input or "thank you" in user_input or "ok" in user_input:
            return JsonResponse({"response": "You're welcome!"})

        else:
            return JsonResponse({"response": "Sorry, I didn't understand that. Try asking about departments, courses, or teachers."})
