<<<<<<< HEAD
from django.shortcuts import render, redirect
from .forms import PassengerForm
from django.contrib import messages

def passenger_booking(request):
    if request.method == 'POST':
        form = PassengerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Booking request received!')
            return redirect('passenger_booking')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PassengerForm()
    return render(request, 'passenger_form.html', {'form': form})
=======
from django.shortcuts import render
from .forms import StudentApplicationForm

# Create your views here.

def application_view(request):
    success = False
    if request.method == 'POST':
        form = StudentApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = StudentApplicationForm()  # Reset form
    else:
        form = StudentApplicationForm()
    return render(request, 'application_form.html', {'form': form, 'success': success})
>>>>>>> d86394519a11ed76f674f6505314aff9d2f209ad
