from django.db import models
from django.db.models import Model


# Create your models here.


class User(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=20)
    email = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=20)
    contact = models.CharField(max_length=50 , unique=True)
    gender = models.CharField(max_length=20)
    def __str__(self):
        return self.username

class G_book(models.Model):
    bid = models.AutoField(primary_key=True)
    uid = models.IntegerField(default=0)
    name = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    contact = models.CharField(max_length=20)
    def __str__(self):
        return self.name

class Admin(models.Model):
    aid = models.AutoField(primary_key=True)
    aname = models.CharField(max_length=20)
    aemail = models.CharField(max_length=50, unique=True)
    apassword = models.CharField(max_length=20)
    def __str__(self):
        return self.aname


class Admin_manage_event(models.Model):
    eid = models.AutoField(primary_key=True)
    ename = models.CharField(max_length=50)
    edate = models.DateField()
    etime = models.TimeField()
    eduration = models.CharField(max_length=20)
    def __str__(self):
        return self.ename





class DailyPractice(models.Model):
    title = models.CharField(max_length=255)
    english_line = models.TextField()
    hindi_line = models.TextField()
    word_meanings = models.JSONField()  # Store word-meaning list or dictionary
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title





#paytm setups
#
# class Payment(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
#     amount = models.DecimalField(max_digits=10, decimal_places=2)
#     order_id = models.CharField(max_length=100, unique=True)
#     checksum = models.CharField(max_length=200, blank=True, null=True)
#     is_paid = models.BooleanField(default=False)
#     date = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return f"{self.name} - {self.amount}"



# Razorpay setups

class Donation(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    amount = models.FloatField()
    razorpay_order_id = models.CharField(max_length=255, null=True, blank=True)
    razorpay_payment_id = models.CharField(max_length=255, null=True, blank=True)
    razorpay_signature = models.CharField(max_length=255, null=True, blank=True)
    status = models.CharField(max_length=50, default="Created")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - ₹{self.amount} ({self.status})"
