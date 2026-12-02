from django.db import models

# Create your models here.
class Patient(models.Model):
    patient_id =models.CharField(max_length=10, unique=True)
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    gender=models.CharField(max_length=10)
    address =models.TextField()
    phone_number=models.CharField(max_length=15)
    email=models.EmailField()

    def __str__(self):#string constructor
        return self.patient_id
#Database model for storing payment records
class Payment(models.Model):
        patient_name = models.CharField(max_length=100)
        phone_number = models.CharField(max_length=15)
        amount = models.DecimalField(max_digits=10, decimal_places=2)
        payment_date = models.DateTimeField(auto_now_add=True)
        checkout_request_id = models.CharField(max_length=100, blank=True, null=True)#own
        #transaction_id = models.CharField(max_length=100, unique=True)
        transaction_id = models.CharField(max_length=100, unique=True, null=True, blank=True)
        

        #def __str__(self):
           # return f"Payment {self.transaction_id} for {self.patient.name}"
        def __str__(self):
            return f"Payment {self.transaction_id or 'Pending'} for {self.patient_name}"
       