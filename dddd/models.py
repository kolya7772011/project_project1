from django.db import models
class dddd (models.Model):
    ati = models.CharField(max_length=100)
    famila = models.CharField(max_length=100)
    jasi = models.IntegerField()
    jili = models.IntegerField()

class dilshat(models.Model):
    ati = models.CharField(max_length=100)
    jasi = models.IntegerField()
    manzil = models.CharField(max_length=1000)
    tel_nomer = models.IntegerField()
class login_parol(models.Model):
    login = models.CharField(max_length=1000)
    parol = models.CharField(max_length=1000) 
class texnopark(models.Model):
    ati = models.CharField(max_length=100)
    famila = models.CharField(max_length=100)
    jasi = models.IntegerField()
    jili = models.IntegerField()
    nomer = models.CharField(max_length=100)