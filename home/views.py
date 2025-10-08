from django.shortcuts import render,redirect
from .forms import Application_form
from .models import *
from django.conf import settings
import razorpay
# Create your views here.

# def index(request):
#     if request.method == "POST":
#         form = Application_form(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('application_data')  # Replace with your success page
#         else:
#             print(form.errors)  # 
#     else:
#         form = Application_form()
#     return render(request, 'index.html', {'form': form})  # 



import razorpay
from django.conf import settings
from django.shortcuts import render, redirect
from .forms import Application_form

def index(request):
    if request.method == "POST":
        form = Application_form(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save()   # Save applicant info

            client = razorpay.Client(
                auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
            )

            # Razorpay order creation
            payment = client.order.create({
                "amount": 50 * 100,  # ₹50 = 5000 paise
                "currency": "INR",
                "payment_capture": 1
            })

            context = {
                "form": form,
                "payment": payment,
                "amount": 50,
                "razorpay_key": settings.RAZORPAY_KEY_ID,
                "applicant": instance,
            }
            return render(request, "payment.html", context)
        else:
            print(form.errors)
    else:
        form = Application_form()

    return render(request, "index.html", {"form": form})
