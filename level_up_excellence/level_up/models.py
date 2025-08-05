from django.db import models

# Create your models here.
class login_table(models.Model):
    username = models.CharField(max_length=60)
    password = models.CharField(max_length=60)
    type = models.CharField(max_length=60)

class hr_table(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    gender = models.CharField(max_length=200)
    place = models.CharField(max_length=200)
    post = models.CharField(max_length=200)
    pin = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    phone = models.BigIntegerField()
    profile = models.FileField()
    LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)

class work_table(models.Model):
    work = models.CharField(max_length=200)
    details = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    date = models.DateField()
    HR = models.ForeignKey(hr_table, on_delete=models.CASCADE)

class teamleader_table(models.Model):
    firstname = models.CharField(max_length=200)
    lastname = models.CharField(max_length=200)
    gender = models.CharField(max_length=200)
    place = models.CharField(max_length=200)
    post = models.CharField(max_length=200)
    pin = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    phone = models.BigIntegerField()
    photo = models.FileField()
    LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)
    HR = models.ForeignKey(hr_table, on_delete=models.CASCADE)

class notification_table(models.Model):
    notification = models.CharField(max_length=200)
    date = models.DateField()

class teamember_table(models.Model):
    firstname = models.CharField(max_length=200)
    lastname = models.CharField(max_length=200)
    gender = models.CharField(max_length=200)
    place = models.CharField(max_length=200)
    post = models.CharField(max_length=200)
    pin = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    phone = models.BigIntegerField()
    photo = models.FileField()
    TEAMLEADER = models.ForeignKey(teamleader_table, on_delete=models.CASCADE)
    LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)

class report_table(models.Model):
    report = models.CharField(max_length=200)
    date = models.DateField()
    WORK = models.ForeignKey(work_table, on_delete=models.CASCADE)




class complaint_table(models.Model):
    complaints = models.CharField(max_length=200)
    date = models.DateField()
    reply = models.CharField(max_length=200)
    TEAMEMBER = models.ForeignKey(teamember_table, on_delete=models.CASCADE)

class doubt_table(models.Model):
    doubts = models.CharField(max_length=200)
    date = models.DateField()
    reply = models.CharField(max_length=200)
    TEAMLEADER = models.ForeignKey(teamleader_table, on_delete=models.CASCADE)
    TEAMEMBER = models.ForeignKey(teamember_table, on_delete=models.CASCADE)

class TL_assign(models.Model):
    date = models.DateField()
    completion_date = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    report = models.CharField(max_length=200)

    TEAMLEADER = models.ForeignKey(teamleader_table, on_delete=models.CASCADE)
    WORK = models.ForeignKey(work_table, on_delete=models.CASCADE)

class TM_assign(models.Model):
    work = models.CharField(max_length=200)
    date = models.DateField()
    completion_date = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    report = models.CharField(max_length=200)
    score = models.FloatField()
    TEAMEMBER = models.ForeignKey(teamember_table, on_delete=models.CASCADE)
    ASSIGNTL = models.ForeignKey(TL_assign, on_delete=models.CASCADE)

class feedback_table(models.Model):
    feedback = models.CharField(max_length=200)
    score = models.CharField(max_length=200)
    date = models.DateField()
    LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)
    REPORT = models.ForeignKey(TL_assign, on_delete=models.CASCADE)