from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login,authenticate,logout
from Patient.forms import PatientForm
from Patient.models import Patient,Payment
from django.views.decorators.http import require_POST

from Patient.serializers import PatientSerializer
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from django.contrib import messages
from django_daraja.mpesa.core import MpesaClient
# Create your views here.
def index(request):
    if request.method =='POST':#POST means they clicked the Register button.
        form =UserCreationForm(request.POST)#Fills the form with what they typed.
        if form.is_valid():#Django checks the data. Are the passwords the same?
            user=form.save()#django saves it. 
            login(request, user)#logs in the user
            return redirect('dashboard')#sends them to the page named dashboard 
    else:
            form = UserCreationForm()   

    return render(request,'index.html',{'form': form})#displays the index.html with the form inside
def userlogin(request):
     if request.method=='POST':
          username=request.POST.get('username')
          password=request.POST.get('password')
          user = authenticate(request,username=username,password=password)
          if user is not None:
               login(request,user)
               return redirect('dashboard')
          else:
               error_message='Invalid username or password'
               return render(request,'login.html',{'error_message':error_message})
     return render(request,'login.html')
def userlogout(request):
     logout(request)
     return redirect('login')
        

# def login(request):
#     return render(request,'login.html')
def dashboard(request):
     patients =Patient.objects.all()
     return render(request,'dashboard.html',{'patients':patients})
               
def bookappointment(request):
    return render(request,'bookappointment.html')
def profile(request):
    return render(request,'profile.html')

def  add_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PatientForm() 
    return render(request, 'add_patient.html', {'form': form})

def edit_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'edit_patient.html', {'form': form, 'patient': patient})
@require_POST
def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()
    return redirect('dashboard')
def patient_detail(request, pk):
    patient=get_object_or_404(Patient,pk=pk)
    return  render(request,"patient_detail.html",{"patient":patient})

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [AllowAny]  # Require authentication for API access

#A view to handle payment processing
def make_payment(request):
    if request.method == 'POST':
        # Handle payment logic here
        # You can access payment details from request.POST
        # For example:
        patient_name = request.POST.get('patient_name')
        phone_number = request.POST.get('phone_number')
        #amount = int(request.POST.get('amount'))
        amount = round(float(request.POST.get('amount', 0)))
        #creating a new payment object
        payment=Payment.objects.create(
            patient_name=patient_name,
            phone_number=phone_number,
            amount=amount
        )
        cl=MpesaClient()
        account_reference = "Hospital Payment"
        transaction_desc = "MedPaymentservices"
        callback_url = "https://darajambili.herokuapp.com/express-payment"
        response=cl.stk_push(phone_number, amount, account_reference,transaction_desc,callback_url)
        if response.response_code == '0':#own
            payment.checkout_request_id = response.checkout_request_id# own
        #payment.transaction_id = response.transaction_id
        payment.save()
        messages.success(request, "Payment initiated successfully. Please complete the payment on your phone.")
        # Perform payment processing (e.g., using M-Pesa API)
        
        # After successful payment, you can save the payment details to the database
        # and redirect to a success page or display a success message.
        
        return redirect('dashboard')  # Redirect to a success page after payment
    else:
        return render(request, 'make_payment.html')  # Render the payment form for GET requests