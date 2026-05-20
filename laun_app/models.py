from django.db import models

# Create your models here.

class login_table(models.Model):
    username=models.CharField(max_length=1000)
    password=models.CharField(max_length=1000)
    type=models.CharField(max_length=1000)


class shop_table(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=1000)
    photo=models.FileField(max_length=1000)
    place=models.CharField(max_length=1000)
    post=models.CharField(max_length=1000)
    pin=models.IntegerField()
    phone=models.BigIntegerField()
    email=models.CharField(max_length=1000)


class cloth_type_table(models.Model):
    name = models.CharField(max_length=1000)
    details = models.CharField(max_length=1000)
class user_table(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    name = models.CharField(max_length=1000)
    place = models.CharField(max_length=1000)
    post = models.CharField(max_length=1000)
    pin = models.IntegerField()
    phone = models.BigIntegerField()
    email = models.CharField(max_length=1000)
    photo = models.FileField(max_length=1000)

class rating_table(models.Model):
    CLOTHTYPE=models.ForeignKey(cloth_type_table,on_delete=models.CASCADE)
    rating=models.BigIntegerField()
    review=models.CharField(max_length=1000)
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)


class service_table(models.Model):
    SHOP=models.ForeignKey(shop_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=1000)
    details=models.CharField(max_length=1000)
    price=models.IntegerField()
    photo=models.FileField(max_length=1000)



class booking_table(models.Model):
    SERVICE=models.ForeignKey(service_table,on_delete=models.CASCADE)
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    CLOTH_TYPE=models.ForeignKey(cloth_type_table,on_delete=models.CASCADE)
    request=models.FileField(max_length=1000)
    status=models.CharField(max_length=1000)
    date=models.DateField()

class payment_table(models.Model):
    BOOKING=models.ForeignKey(booking_table,on_delete=models.CASCADE)
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    amount=models.IntegerField()
    date=models.DateField()

class delivery_boy_table(models.Model):
    LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)
    name = models.CharField(max_length=1000)
    place = models.CharField(max_length=1000)
    post = models.CharField(max_length=1000)
    pin = models.IntegerField()
    phone = models.BigIntegerField()
    email = models.CharField(max_length=1000)
    photo = models.FileField(max_length=1000)


class location_table(models.Model):
    DELIVERY=models.ForeignKey(delivery_boy_table, on_delete=models.CASCADE)
    latitude=models.FloatField()
    longitude=models.FloatField()


class assign_table(models.Model):
    BOOKING=models.ForeignKey(booking_table, on_delete=models.CASCADE)
    DELIVERY=models.ForeignKey(delivery_boy_table, on_delete=models.CASCADE)
    date=models.DateField()
    status = models.CharField(max_length=1000)


class complaint_table(models.Model):
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    complaint=models.CharField(max_length=1000)
    date=models.DateField()
    replay=models.CharField(max_length=5000)


class chat_table(models.Model):
    FROMID=models.ForeignKey(user_table, on_delete=models.CASCADE)
    TOID =models.ForeignKey(delivery_boy_table, on_delete=models.CASCADE)
    date=models.DateField()

