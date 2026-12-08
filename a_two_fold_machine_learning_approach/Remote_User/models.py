from django.db import models

# Create your models here.
from django.db.models import CASCADE


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    gender= models.CharField(max_length=30)
    address= models.CharField(max_length=30)


class detect_iot_botnet_attacks(models.Model):

    Sender_IP= models.TextField()
    Sender_Port= models.TextField()
    Target_Ip= models.TextField()
    Target_Port= models.TextField()
    Transport_Protocol= models.TextField()
    Duration= models.TextField()
    AvgDuration= models.TextField()
    PBS= models.TextField()
    AvgPBS= models.TextField()
    TBS= models.TextField()
    PBR= models.TextField()
    AvgPBR= models.TextField()
    TBR= models.TextField()
    Missed_Bytes= models.TextField()
    Packets_Sent= models.TextField()
    Packets_Received= models.TextField()
    SRPR= models.TextField()
    Prediction= models.TextField()


class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)