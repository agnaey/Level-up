import datetime
import json

from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.http.response import JsonResponse
from django.shortcuts import render, redirect

# Create your views here.
from level_up.models import *

import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

def login1(request):
    return render(request,'loginindex.html')


def logout(request):
    auth.logout(request)
    return render(request,'loginindex.html')


def logincode(request):
    uname=request.POST['textfield']
    password=request.POST['password']
    try:
        ob=login_table.objects.get(username=uname,password=password)
        if ob.type=='admin':
            auth_obj = auth.authenticate(username="admin", password="admin")
            if auth_obj is not None:
                auth.login(request, auth_obj)
            return HttpResponse('''<script> alert("welcome to admin home");window.location="/admin_hom"</script>''')
        elif ob.type=="hr":
            auth_obj = auth.authenticate(username="admin", password="admin")
            if auth_obj is not None:
                auth.login(request, auth_obj)

            request.session['lid']=ob.id
            return HttpResponse('''<script> alert("welcome to HR home");window.location="/hr_hom"</script>''')
        elif ob.type=="tl":
            auth_obj = auth.authenticate(username="admin", password="admin")
            if auth_obj is not None:
                auth.login(request, auth_obj)

            request.session['lid']=ob.id
            return HttpResponse('''<script> alert("welcome to tl home");window.location="/tam_lader_hom"</script>''')
        elif ob.type == "tm":
            auth_obj = auth.authenticate(username="admin", password="admin")
            if auth_obj is not None:
                auth.login(request, auth_obj)

            request.session['lid'] = ob.id
            return HttpResponse('''<script> alert("welcome to tm home");window.location="/tam_mem_hom"</script>''')
        elif ob.type == "tm":
            auth_obj = auth.authenticate(username="admin", password="admin")
            if auth_obj is not None:
                auth.login(request, auth_obj)
        # elif ob.type=="TM":
        #     return HttpResponse('''<script> alert("welcome to admin home");window.location="/TM_ad"</script>''')
        else:
            return HttpResponse('''<script> alert("invalid username or password");window.location="/"</script>''')
    except:
        return HttpResponse('''<script> alert("invalid username or password");window.location="/"</script>''')


@login_required(login_url='/')
def add_fbk_tl(request,id):
    request.session['rrid']=id
    return redirect('/add_fbk_tl1')


@login_required(login_url='/')
def add_fbk_tl1(request):
    return render(request, 'hr/Add Feedback to TL.html')

@login_required(login_url='/')
def dropdown_add_fbk_tl(request):
    ob = teamleader_table.objects.all()
    return render(request, 'hr/Add Feedback to TL.html',{"val":ob})

@login_required(login_url='/')
def add_add_fbk_tl(request):
    feed=request.POST['textfield']

    ob=feedback_table()
    ob.feedback=feed
    ob.score=0
    ob.date=datetime.date.today()
    ob.LOGIN=login_table.objects.get(id=request.session['lid'])
    ob.REPORT=TL_assign.objects.get(id=request.session['rrid'])
    ob.save()

    return HttpResponse('''<script> alert("sent");window.location="/vew_rpt#about"</script>''')






@login_required(login_url='/')
def add_wrk(request):
    ob=teamleader_table.objects.all()
    return render(request, 'hr/Add Work.html',{'val':ob})


@login_required(login_url='/')
def add_works(request):
    tml=request.POST['select']
    wrk=request.POST['textfield']
    dlt=request.POST['textarea']
    ob=work_table()
    ob.work=wrk
    ob.details=dlt
    ob.status='pending'
    ob.date = datetime.date.today()
    ob.HR=hr_table.objects.get(LOGIN__id=request.session['lid'])
    ob.save()
    obb=TL_assign()
    obb.TEAMLEADER=teamleader_table.objects.get(id=tml)
    obb.completion_date=0
    obb.status="assigned"
    obb.report=0
    obb.WORK=ob
    obb.date=datetime.datetime.today()
    obb.save()
    return HttpResponse('''<script> alert("sucessfully added");window.location="/mang_wrk#about"</script>''')



@login_required(login_url='/')
def edit_TL(request,id):
    ob = teamleader_table.objects.get(id=id)
    request.session['tlid'] = ob.id

    return redirect("/edit_TL1#about")

@login_required(login_url='/')
def edit_TL1(request):
    id=request.session['tlid']
    ob = teamleader_table.objects.get(id=id)
    request.session['tlid'] = ob.id

    return render(request, 'hr/edit_TL.html', {'val': ob})



@login_required(login_url='/')
def edit_TLcode(request):
    try:
        fname = request.POST['textfield']
        lname = request.POST['textfield2']
        image = request.FILES['file']
        fs = FileSystemStorage()
        fn = fs.save(image.name, image)
        gender = request.POST['radiobutton']
        place = request.POST['textfield3']
        post = request.POST['textfield4']
        pin = request.POST['textfield5']
        phone = request.POST['textfield6']
        email = request.POST['textfield7']


        ob1 = teamleader_table.objects.get(id=request.session['tlid'] )
        ob1.firstname = fname
        ob1.lastname = lname
        ob1.gender = gender
        ob1.place = place
        ob1.post = post
        ob1.pin = pin
        ob1.email = email
        ob1.phone = phone
        ob1.photo = fn
        ob1.HR = hr_table.objects.get(LOGIN__id=request.session['lid'])
        ob1.save()
        return HttpResponse('''<script> alert("sucessfully edited");window.location="/manage_TL#about"</script>''')

    except:
        fname = request.POST['textfield']
        lname = request.POST['textfield2']
        gender = request.POST['radiobutton']
        place = request.POST['textfield3']
        post = request.POST['textfield4']
        pin = request.POST['textfield5']
        phone = request.POST['textfield6']
        email = request.POST['textfield7']

        ob1 = teamleader_table.objects.get(id=request.session['tlid'])
        ob1.firstname = fname
        ob1.lastname = lname
        ob1.gender = gender
        ob1.place = place
        ob1.post = post
        ob1.pin = pin
        ob1.email = email
        ob1.phone = phone
        ob1.HR = hr_table.objects.get(LOGIN__id=request.session['lid'])
        ob1.save()
        return HttpResponse('''<script> alert("sucessfully edited");window.location="/manage_TL#about"</script>''')

@login_required(login_url='/')
def add_add(request):
    return render(request, 'admin/Add.html')


@login_required(login_url='/')
def admin_hom(request):
    request.session['si'] = 'adm_hm'
    return render(request, 'admin/index.html')

@login_required(login_url='/')
def blok_unblok_tl(request):
    request.session['si'] = 'bok_ubk_tl'
    ob=teamleader_table.objects.all()
    return render(request, 'hr/Block or Unblock TL.html',{'val':ob})

@login_required(login_url='/')
def blok_tl(request,id):
    ob=login_table.objects.get(id=id)
    ob.type="blocked"
    ob.save()
    return HttpResponse('''<script> alert("sucessfully blocked");window.location="/blok_unblok_tl#about"</script>''')

@login_required(login_url='/')
def unblok_tl(request,id):
    ob = login_table.objects.get(id=id)
    ob.type = "tl"
    ob.save()
    return HttpResponse('''<script> alert("sucessfully unblocked");window.location="/blok_unblok_tl#about"</script>''')

@login_required(login_url='/')
def search_blok_unblok_tl(request):
    name=request.POST['textfield']
    ob =teamleader_table.objects.filter(firstname__icontains=name)
    return render(request, 'hr/Block or Unblock TL.html',{"val":ob})

@login_required(login_url='/')
def complaint_send_reply(request):
    ob=complaint_table.objects.all()
    return render(request, 'admin/Complaint and send reply.html',{"val":ob})

@login_required(login_url='/')
def hr_hom(request):
    request.session['si']="hr_hm"
    return render(request, 'hr/HR Home.html')

@login_required(login_url='/')
def mang_hr(request):
    request.session['si'] = 'mg_hr'
    ob=hr_table.objects.all()
    return render(request, 'admin/Manage HR.html',{"val":ob})


@login_required(login_url='/')
def search_hr(request):
    name=request.POST['textfield']
    ob=hr_table.objects.filter(first_name__startswith=name)
    return render(request, 'admin/Manage HR.html',{"val":ob})



@login_required(login_url='/')
def delete_hr(request,id):
    hr_obj = hr_table.objects.get(id=id)
    login_obj = login_table.objects.get(id=hr_obj.LOGIN.id)
    login_obj.delete()
    return HttpResponse('''<script> alert("sucessfully Deleted");window.location="/mang_hr#about"</script>''')

@login_required(login_url='/')
def edit_hr(request, id):
    request.session['hr_id'] = id
    return redirect('/edit_hr1')

@login_required(login_url='/')
def edit_hr1(request):
    hr_obj = hr_table.objects.get(id=request.session['hr_id'] )
    return render(request, 'admin/edit HR.html', {'hr_obj': hr_obj})

@login_required(login_url='/')
def edit_hr_code(request):
    try:
        fname=request.POST['textfield']
        lname=request.POST['textfield2']
        image=request.FILES['textfield3']
        fs=FileSystemStorage()
        fsave=fs.save(image.name,image)
        gender=request.POST['radiobutton']
        place=request.POST['textfield4']
        post=request.POST['textfield5']
        pin=request.POST['textfield6']
        phone=request.POST['textfield7']
        email=request.POST['textfield8']

        ob1=hr_table.objects.get(id=request.session['hr_id'])
        ob1.first_name=fname
        ob1.last_name=lname
        ob1.gender=gender
        ob1.place=place
        ob1.post=post
        ob1.pin=pin
        ob1.email=email
        ob1.phone=phone
        ob1.profile=fsave
        ob1.save()
        return HttpResponse('''<script> alert("sucessfully Edited");window.location="/mang_hr#about"</script>''')
    except:
        fname = request.POST['textfield']
        lname = request.POST['textfield2']
        gender = request.POST['radiobutton']
        place = request.POST['textfield4']
        post = request.POST['textfield5']
        pin = request.POST['textfield6']
        phone = request.POST['textfield7']
        email = request.POST['textfield8']

        ob1 = hr_table.objects.get(id=request.session['hr_id'])
        ob1.first_name = fname
        ob1.last_name = lname
        ob1.gender = gender
        ob1.place = place
        ob1.post = post
        ob1.pin = pin
        ob1.email = email
        ob1.phone = phone
        ob1.save()
        return HttpResponse('''<script> alert("sucessfully Edited");window.location="/mang_hr#about"</script>''')

@login_required(login_url='/')
def mang_noti(request):
    return render(request, 'admin/Manage Notification.html')

@login_required(login_url='/')
def mang_rept(request):
    request.session['si'] = 'mg_rept'
    ob=report_table.objects.all()
    return render(request, 'tl/Manage Report.html',{"val":ob})

@login_required(login_url='/')
def mang_rept_search(request):
    dt = request.POST['textfield']
    ob = report_table.objects.filter(date__icontains=dt)
    return render(request, 'tl/Manage Report.html',{"val":ob,'date':dt})

@login_required(login_url='/')
def dele_mang_rept(request,id):
    ob=report_table.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script> alert("sucessfully deleted");window.location="/mang_rept#about"</script>''')

@login_required(login_url='/')
def add_rept(request):
    ob=work_table.objects.all()
    return render(request, 'tl/Add Report.html',{"val":ob})

@login_required(login_url='/')
def add_rept_code(request):
    report=request.FILES['textfield']
    fs=FileSystemStorage()
    fn=fs.save(report.name,report)
    work=request.POST['select']

    ob=report_table()
    ob.report=fn
    ob.WORK=work_table.objects.get(id=work)
    ob.date=datetime.datetime.today()
    ob.save()
    return HttpResponse('''<script> alert("sucessfully Added");window.location="/mang_rept#about"</script>''')






@login_required(login_url='/')
def mang_wrk(request):
    request.session['si'] = 'mg_wrk'
    ob=TL_assign.objects.all()
    return render(request, 'hr/Manage Work.html',{"val":ob})

@login_required(login_url='/')
def send_rply(request):
    return render(request, 'admin/Send Reply.html')

@login_required(login_url='/')
def tam_lader_hom(request):
    request.session['si']='home'
    return render(request, 'tl/Team Leader Home.html')

@login_required(login_url='/')
def updat_wrk_stats(request):
    request.session['si'] = 'udte_wk_sts'
    ob=work_table.objects.all()
    return render(request, 'tl/Update Work Status.html',{"val":ob})

@login_required(login_url='/')
def updat_stats(request,id):
    request.session['w_id'] = id
    return render(request,'tl/update status.html')

@login_required(login_url='/')
def updat_statscode(request):
    status = request.POST['textfield']
    ob=work_table.objects.get(id=request.session['w_id'])
    ob.status=status
    ob.save()


    return HttpResponse('''<script> alert("sucessfully Added");window.location="/updat_wrk_stats#about"</script>''')

@login_required(login_url='/')
def search_updat_wrk_stats(request):
    dt = request.POST['textfield']
    ob = work_table.objects.filter(date = dt)
    return render(request, 'tl/Update Work Status.html',{"val":ob,'date':dt})

@login_required(login_url='/')
def vew_noti(request):
    request.session['si'] = 'vw_noti'
    ob = notification_table.objects.all()
    return render(request, 'hr/View Notification.html',{"val":ob})

@login_required(login_url='/')
def noti_search(request):
    dt = request.POST['textfield']
    ob = notification_table.objects.filter(date = dt)
    return render(request, 'hr/View Notification.html',{"val":ob,'date': dt})

@login_required(login_url='/')
def vew_rpt(request):
    request.session['si'] = 'vw_rt'
    ob= TL_assign.objects.all()
    obb=teamleader_table.objects.all
    return render(request, 'hr/View Report.html',{"val":ob,'val1':obb})

@login_required(login_url='/')
def dropdown_vew_rpt(request):
    hr = request.POST['select']
    ob = TL_assign.objects.filter(TEAMLEADER__id=hr)
    ob1=teamleader_table.objects.all()
    return render(request, 'hr/View Report.html',{"val":ob ,'val1':ob1 ,'wrk':int(hr)})

@login_required(login_url='/')
def manage_TL(request):
    request.session['si'] = 'mng_tl'
    ob = teamleader_table.objects.filter(HR__LOGIN__id=request.session.get('lid'))
    return render(request, 'hr/manage_TL.html', {"val":ob})

@login_required(login_url='/')
def add_tl(request):
    return render(request,'hr/Add TL.html')

@login_required(login_url='/')
def delete_tl(request,id):
    tl_obj = teamleader_table.objects.get(id=id)
    login_obj = login_table.objects.get(id=tl_obj.LOGIN.id)
    login_obj.delete()
    return HttpResponse('''<script> alert("sucessfully Deleted");window.location="/manage_TL#about"</script>''')



@login_required(login_url='/')
def addtlcode(request):
    print(request.session['lid'],"======================================")
    fname=request.POST['textfield']
    lname=request.POST['textfield2']
    image=request.FILES['file']
    fs=FileSystemStorage()
    fn=fs.save(image.name,image)
    gender=request.POST['radiobutton']
    place=request.POST['textfield3']
    post=request.POST['textfield4']
    pin=request.POST['textfield5']
    phone=request.POST['textfield6']
    email=request.POST['textfield7']
    username=request.POST['textfield8']
    password=request.POST['textfield9']


    ob=login_table()
    ob.username=username
    ob.password=password
    ob.type='tl'
    ob.save()

    ob1=teamleader_table()
    ob1.firstname=fname
    ob1.lastname=lname
    ob1.gender=gender
    ob1.place=place
    ob1.post=post
    ob1.pin=pin
    ob1.email=email
    ob1.phone=phone
    ob1.photo=fn
    ob1.LOGIN = ob
    ob1.HR=hr_table.objects.get(LOGIN__id=request.session['lid'])
    ob1.save()
    return HttpResponse('''<script> alert("sucessfully Added");window.location="/manage_TL#about"</script>''')



@login_required(login_url='/')
def vew_wrk_stat(request):
    request.session['si'] = 'vw_wrk_stat'
    ob = hr_table.objects.all()
    return render(request, 'admin/View Work Status.html',{"val":ob,})

@login_required(login_url='/')
def dropdown_wrk_stat(request):
    hr = request.POST['select']
    ob = hr_table.objects.all()
    ob1=work_table.objects.filter(HR_id=hr)
    return render(request, 'admin/View Work Status.html',{"val":ob ,'val1':ob1 ,'wrk':int(hr)})


# def search_wrk_stat(request):
#     ob=work_table.objects.filter()
#     ob1 = hr_table.objects.all()
#     return render(request, 'admin/View Work Status.html',{"val":ob,'hr':ob1})
@login_required(login_url='/')
def vew_wrk(request):
    ob=work_table.objects.all()
    return render(request, 'tl/View Work.html',{"val":ob})

@login_required(login_url='/')
def vew_wrk_search(request):
    dt = request.POST['textfield']
    ob = work_table.objects.filter(date = dt)
    return render(request, 'tl/View Work.html',{"val":ob,'date':dt})

@login_required(login_url='/')
def Vew_comp_snd_rply(request):
    request.session['si'] = 'vw_comp'
    ob=complaint_table.objects.all()
    return render(request, 'admin/View Complaint and Send Reply.html',{"val":ob})

@login_required(login_url='/')
def sendreplay(request,id):
    request.session['cid']=id
    return render(request, 'admin/Send Reply.html')

@login_required(login_url='/')
def Vew_comp_snd_rplycode(request):
    Vew_comp_snd_rply = request.POST['textfield']
    ob = complaint_table.objects.get(id=request.session['cid'])
    ob.reply=Vew_comp_snd_rply
    ob.save()
    return HttpResponse('''<script> alert("replied");window.location="/Vew_comp_snd_rply#about"</script>''')

@login_required(login_url='/')
def complaint_search(request):
    dt = request.POST['textfield']
    ob = complaint_table.objects.filter(date = dt)
    return render(request, 'admin/View Complaint and Send Reply.html',{"val":ob, 'date': dt})





@login_required(login_url='/')
def snd_noti(request):
    request.session['si'] = 'sd_not'
    ob=notification_table.objects.all()
    return render(request, 'admin/Send notification.html',{"val":ob})


@login_required(login_url='/')
def snd_notification(request):

    return render(request, 'admin/send notification12.html')

@login_required(login_url='/')
def notific2(request):
    noti = request.POST['textfield']
    ob = notification_table()
    ob.notification = noti
    ob.date = datetime.datetime.today()
    ob.save()
    return HttpResponse('''<script> alert("sucessfully send");window.location="/snd_noti#about"</script>''')


@login_required(login_url='/')
def delete_noti(request,id):
    ob=notification_table.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script> alert("sucessfully deleted");window.location="/snd_noti#about"</script>''')


@login_required(login_url='/')
def add_hr_t2(request):
    return render(request, 'admin/Add HR.html')


@login_required(login_url='/')
def addhrcode(request):
    fname=request.POST['textfield']
    lname=request.POST['textfield2']
    image=request.FILES['textfield3']
    fs=FileSystemStorage()
    fn=fs.save(image.name,image)
    gender=request.POST['radiobutton']
    place=request.POST['textfield4']
    post=request.POST['textfield5']
    pin=request.POST['textfield6']
    phone=request.POST['textfield7']
    email=request.POST['textfield8']
    username=request.POST['textfield9']
    password=request.POST['textfield10']


    ob=login_table()
    ob.username=username
    ob.password=password
    ob.type='hr'
    ob.save()

    ob1=hr_table()
    ob1.first_name=fname
    ob1.last_name=lname
    ob1.gender=gender
    ob1.place=place
    ob1.post=post
    ob1.pin=pin
    ob1.email=email
    ob1.phone=phone
    ob1.profile=fn
    ob1.LOGIN = ob
    ob1.save()
    return HttpResponse('''<script> alert("sucessfully Added");window.location="/mang_hr#about"</script>''')



@login_required(login_url='/')
def vew_TM(request):
    request.session['si']='vtm'
    ob=teamember_table.objects.all()
    return render(request, 'tl/view TM.html',{"val":ob})

@login_required(login_url='/')
def dele_vew_TM(request,id):
    ob=teamember_table.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script> alert("sucessfully deleted");window.location="/vew_TM#about"</script>''')

@login_required(login_url='/')
def add_vew_TM(request):
    ob=teamember_table.objects.all()
    return render(request, 'tl/view TM.html',{'val':ob})

@login_required(login_url='/')
def addtmcode(request):
    firstname = request.POST['textfield']
    lastname = request.POST['textfield2']
    image = request.FILES['textfield3']
    fs = FileSystemStorage()
    fn = fs.save(image.name, image)
    gender = request.POST['radiobutton']
    place = request.POST['textfield4']
    post = request.POST['textfield5']
    pin = request.POST['textfield6']
    phone = request.POST['textfield7']
    email = request.POST['textfield8']
    username = request.POST['textfield9']
    password = request.POST['textfield10']

    ob = login_table()
    ob.username = username
    ob.password = password
    ob.type = 'teammember'
    ob.save()

    ob1 = teamember_table()
    ob1.firstname = firstname
    ob1.lastname = lastname
    ob1.gender = gender
    ob1.place = place
    ob1.post = post
    ob1.pin = pin
    ob1.email = email
    ob1.phone = phone
    ob1.profile = fn
    ob1.LOGIN = ob
    ob1.TEAMLEADER=teamleader_table.objects.get(LOGIN__id=request.session['lid'])
    ob1.save()
    return HttpResponse('''<script> alert("sucessfully Added");window.location="/add_vew_TM#about"</script>''')

@login_required(login_url='/')
def TM_ad(request):
    return render(request, 'tl/AddTM.html')

@login_required(login_url='/')
def editvew_TM(request,id):
    request.session['et']=id
    tm_obj = teamember_table.objects.get(id=id)
    return render(request, 'tl/editTM.html',{"val":tm_obj})

@login_required(login_url='/')
def edittmcode(request):
    try:
        firstname = request.POST['textfield']
        lastname = request.POST['textfield2']
        image = request.FILES['textfield3']
        fs = FileSystemStorage()
        fn = fs.save(image.name, image)
        gender = request.POST['radiobutton']
        place = request.POST['textfield4']
        post = request.POST['textfield5']
        pin = request.POST['textfield6']
        phone = request.POST['textfield7']
        email = request.POST['textfield8']

        ob1 = teamember_table.objects.get(id=request.session['et'])
        ob1.firstname = firstname
        ob1.lastname = lastname
        ob1.gender = gender
        ob1.place = place
        ob1.post = post
        ob1.pin = pin
        ob1.email = email
        ob1.phone = phone
        ob1.photo = fn
        ob1.save()

        return HttpResponse('''<script> alert("edit Success");window.location="/vew_TM#about"</script>''')
    except:
        firstname = request.POST['textfield']
        lastname = request.POST['textfield2']
        gender = request.POST['radiobutton']
        place = request.POST['textfield4']
        post = request.POST['textfield5']
        pin = request.POST['textfield6']
        phone = request.POST['textfield7']
        email = request.POST['textfield8']

        ob1 = teamember_table.objects.get(id=request.session['et'])
        ob1.firstname = firstname
        ob1.lastname = lastname
        ob1.gender = gender
        ob1.place = place
        ob1.post = post
        ob1.pin = pin
        ob1.email = email
        ob1.phone = phone
        ob1.save()

        return HttpResponse('''<script> alert("edit Success");window.location="/vew_TM#about"</script>''')

@login_required(login_url='/')
def mng_wrk(request):

    return render(request, 'tl/Manage Work.html')




@login_required(login_url='/')
def mang_wrk_dele(request,id):
    ob=TL_assign.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script> alert("sucessfully deleted");window.location="/mang_wrk#about"</script>''')

@login_required(login_url='/')
def search_wrk(request):
    name=request.POST['textfield']
    ob =TL_assign.objects.filter(TEAMLEADER__firstname__icontains=name)
    return render(request, 'hr/Manage Work.html',{"val":ob})

@login_required(login_url='/')
def edit_mang_wrk(request, id):
    hr_obj = TL_assign.objects.get(id=id)
    request.session['hr_id'] = hr_obj.id
    ob = teamleader_table.objects.all()
    ob1=work_table.objects.get(id=hr_obj.WORK.id)
    request.session['wid']=ob1.id
    return redirect("/edit_mang_wrk1#about")

@login_required(login_url='/')
def edit_mang_wrk1(request):
    id=request.session['hr_id']
    hr_obj = TL_assign.objects.get(id=id)
    request.session['hr_id'] = hr_obj.id
    ob = teamleader_table.objects.all()
    ob1=work_table.objects.get(id=hr_obj.WORK.id)
    request.session['wid']=ob1.id
    return render(request, 'hr/edit_mang_wrk.html', {'hr_obj': hr_obj,'val':ob})

@login_required(login_url='/')
def edit_mang_wrk_code(request):
    tml = request.POST['select']
    wrk = request.POST['textfield']
    dlt = request.POST['textarea']
    ob = work_table.objects.get(id=request.session['wid'])
    ob.work = wrk
    ob.details = dlt
    ob.status = 'pending'
    ob.date = datetime.date.today()
    ob.HR = hr_table.objects.get(LOGIN__id=request.session['lid'])
    ob.save()
    obb = TL_assign.objects.get(id=request.session['hr_id'] )
    obb.TEAMLEADER = teamleader_table.objects.get(id=tml)
    obb.completion_date = 0
    obb.status = "assigned"
    obb.report = 0
    obb.WORK = ob
    obb.date = datetime.datetime.today()
    obb.save()
    return HttpResponse('''<script> alert("sucessfully added");window.location="/mang_wrk#about"</script>''')

@login_required(login_url='/')
def tl_add_wrks(request):
    return render(request, 'tl/Add Work.html')

@login_required(login_url='/')
def snd_feed(request):
    return render(request, 'tl/Send Feedback.html')

@login_required(login_url='/')
def Vew_dubt_tl(request):
    request.session['si'] = 'vw_dbt_tl'
    ob=doubt_table.objects.all()
    return render(request, 'tl/View Doubt Tl.html',{"val":ob})

@login_required(login_url='/')
def search_Vew_dubt_tl(request):
    name=request.POST['textfield']
    from django.db.models import Q
    ob = doubt_table.objects.filter(Q(TEAMEMBER__firstname__icontains=name) )
    return render(request, 'tl/View Doubt Tl.html',{"val":ob})

@login_required(login_url='/')
def snd_rpy_tl2(request):
    return render(request, 'tl/Send Reply TL.html')

@login_required(login_url='/')
def snd_rpy_tl(request,id):
    request.session['rrid'] = id
    return redirect('/snd_rpy_tl2')

@login_required(login_url='/')
def snd_snd_rpy_tl(request):
    snd = request.POST['textfield']
    ob = doubt_table.objects.get(id=request.session['rrid'])
    ob.reply = snd
    ob.save()
    return HttpResponse('''<script> alert("sucessfully send");window.location="/Vew_dubt_tl#about"</script>''')

@login_required(login_url='/')
def assin_tsk_tem(request):
    request.session['si'] = 'assin_tsk'
    ob=TM_assign.objects.filter(ASSIGNTL__TEAMLEADER__LOGIN__id=request.session['lid'])
    return render(request, 'tl/assign task to team.html',{"val": ob})

@login_required(login_url='/')
def update_report_tlp(request,id):
    request.session['rrid']=id
    return render(request,"tl/Add_report.html")
@login_required(login_url='/')
def update_report_tl(request):
    snd = request.POST['textarea']
    ob = TM_assign.objects.get(id=request.session['rrid'])
    ob.report = snd
    sid = SentimentIntensityAnalyzer()

    # Sample text
    text =snd

    # Perform sentiment analysis
    scores = sid.polarity_scores(text)

    # Output the sentiment scores
    print("Sentiment scores:", scores)

    # Determine overall sentiment
    if scores['compound'] >= 0.05:
        print("Overall sentiment: Positive")
    elif scores['compound'] <= -0.05:
        print("Overall sentiment: Negative")
    else:
        print("Overall sentiment: Neutral")
    scr=2.5
    if scores['pos']>scores['neg']:
        scr=scores['pos']*5
        if scr<2.5:
            scr=scr+2.5
    else:
        scr = scores['neg'] * 5
        if scr >= 2.5:
            scr = scr - 2.5
    ob.score=scr
    ob.save()



    return HttpResponse('''<script> alert("sucessfully send");window.location="/assin_tsk_tem#about"</script>''')

@login_required(login_url='/')
def add_assin_tsk_tem(request):
    ob=work_table.objects.all()
    ob1=teamember_table.objects.all()
    return render(request, 'tl/add assign tsk to team.html',{"val":ob,'val1':ob1})


@login_required(login_url='/')
def add_assin_tsk_temcode(request):
    lastdate=request.POST['textfield']
    work=request.POST['select']
    tm=request.POST['select2']
    task=request.POST['text']
    ob=TM_assign()
    ob.report='pending'
    ob.date=datetime.datetime.today()
    ob.completion_date=lastdate
    ob.WORK=work_table.objects.get(id=work)
    ob.status='pending'
    ob.score=0
    ob.work=task
    ob.TEAMEMBER=teamember_table.objects.get(id=tm)
    ob.ASSIGNTL_id=work

    ob.save()
    return HttpResponse('''<script> alert("sucessfully saved");window.location="/assin_tsk_tem#about"</script>''')

@login_required(login_url='/')
def blok_unblok_tm(request):
    request.session['si'] = 'bok_unbok_tm'
    ob=teamember_table.objects.all()
    return render(request, 'tl/Block or Unblock TM.html',{'val':ob})

def perfom_rept(request):
    request.session['si'] = 'prfm_rpt'
    ob=TM_assign.objects.all()
    ob=teamember_table.objects.all()
    for i in ob:
        obs=TM_assign.objects.filter(TEAMEMBER__id=i.id).exclude(score=0)
        dcr=0
        try:
            for j in obs:
                dcr+=j.score
            dcr=dcr/len(obs)
        except:
            pass
        i.scr=dcr

    return render(request,'admin/pr.html',{'val':ob})

def perfom_score(request):
    request.session['si'] = 'per_scr'
    ob=TM_assign.objects.all()
    ob=teamember_table.objects.all()
    for i in ob:
        obs=TM_assign.objects.filter(TEAMEMBER__id=i.id).exclude(score=0)
        dcr=0
        try:
            for j in obs:
                dcr+=j.score
            dcr=dcr/len(obs)
        except:
            pass
        i.scr=dcr

    return render(request,'hr/pr.html',{'val':ob})



@login_required(login_url='/')
def blok_tm(request,id):
    ob=login_table.objects.get(id=id)
    ob.type="blocked"
    ob.save()
    return HttpResponse('''<script> alert("sucessfully blocked");window.location="/blok_unblok_tm#about"</script>''')

@login_required(login_url='/')
def unblok_tm(request,id):
    ob = login_table.objects.get(id=id)
    ob.type = "tm"
    ob.save()
    return HttpResponse('''<script> alert("sucessfully unblocked");window.location="/blok_unblok_tm#about"</script>''')

@login_required(login_url='/')
def search_blok_unblok_tm(request):
    name=request.POST['textfield']
    ob =teamember_table.objects.filter(firstname__icontains=name)
    return render(request, 'hr/Block or Unblock TL.html',{"val":ob})




@login_required(login_url='/')
def snd_compl_vew_rpy(request):
    return render(request,'tm/Send Complaint and View Reply.html')


@login_required(login_url='/')
def tam_mem_hom(request):
    request.session['si']='home'
    return render(request, 'tm/Team Member Home.html')

@login_required(login_url='/')
def veww_dut(request):
    return render(request,'tm/View Doubt.html')


@login_required(login_url='/')
def vew_notisss(request):
    request.session['si'] = 'vew_notisss'
    ob = notification_table.objects.all()
    return render(request, 'tm/View Notificationsss.html',{"val":ob})


#_________________________________ANDROID_______________________________



def login_code(request):
    username = request.POST['uname']
    password = request.POST['pass']
    try:
        users = login_table.objects.get(username=username, password=password)
        if users is None:
            data = {"task": "invalid"}

        else:
            data = {"task": "valid", "id": users.id}
            r = json.dumps(data)
            return HttpResponse(r)
    except:
        data = {"task": "invalid"}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)


def send_complaint_app(request):
    complaints = request.POST["Complaint"]
    tid = request.POST["lid"]
    date = datetime.datetime.now()
    reply = "waiting"
    complaint_obj = complaint_table()
    complaint_obj.complaints = complaints
    complaint_obj.date = date
    complaint_obj.reply = reply
    complaint_obj.TEAMEMBER = teamember_table.objects.get(LOGIN__id=tid)
    complaint_obj.save()
    data = {'task': 'valid'}
    r = json.dumps(data)
    return HttpResponse(r)


def reply_app(request):
    tid = request.POST['tid']
    complaint_obj = complaint_table.objects.filter(TEAMEMBER__LOGIN__id=tid)
    data = []
    for i in complaint_obj:
        row = {'Complaint': i.complaints, 'Reply': i.reply, 'Date': str(i.date)}
        data.append(row)
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)


def view_my_work_app(request):
    lid=request.POST['lid']
    work_obj = TM_assign.objects.filter(TEAMEMBER__LOGIN__id=lid)
    data = []
    for i in work_obj:
        row = {'work': i.work, 'completion_date': i.completion_date, 'date': str(i.date) ,'status': i.status,"aid":i.id}
        data.append(row)
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)


def view_notification_app(request):
    noti_obj = notification_table.objects.all()
    data = []
    for i in noti_obj:
        row = {'notification': i.notification, 'date': str(i.date)}
        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)


def view_work_rpt_app(request):
    print("$$$$$$$$$$$$$$$$$$$$$")
    lid=request.POST['lid']
    report_obj = TM_assign.objects.filter(TEAMEMBER__LOGIN__id=lid)
    data = []
    for i in report_obj:
        row = {'work': i.work, 'report': str(i.status), 'Date': str(i.date)}
        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)



def tm_update_work(request):
    aid=request.POST['aid']
    report=request.POST['report']
    report_obj = TM_assign.objects.get(id=aid)
    report_obj.status=report
    report_obj.save()
    return JsonResponse({"task":"valid"})






