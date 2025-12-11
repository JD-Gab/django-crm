from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .forms import SignUpForm, AddRecordForm
from .models import Record


# Create your views here.
def home(request):
    records = Record.objects.all()

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password...')
            return redirect('home')
    return render(request, 'home.html', {'records': records})

def user_register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = SignUpForm()
        return render(request, 'register.html', {'form': form})
    
    return render(request, 'register.html', {'form': form})

def user_record(request,id):
    if request.user.is_authenticated:
        record = Record.objects.get(id=id)
        return render(request, 'record.html', {'record': record })
    else:
        messages.error(request, 'You must be logged in to view this...')
        return redirect('home')

def delete_record(request,id):
    if request.user.is_authenticated:
        record = Record.objects.get(id=id)
        record.delete()
        messages.success(request, 'Record deleted successfully.')
        return redirect('home')
    else:
        messages.errors(request, 'You must be logged in to delete records.')
        return redirect('home')

def add_record(request):
    form = AddRecordForm(request.POST or None)
    if request.user.is_authenticated:
        if request.method == 'POST':
            if form.is_valid():
                form.save()
                messages.success(request, 'Record added successfully!')
                return redirect('home')
    else:
        messages.error(request, 'You must be logged in to add records.')
        return redirect('home')
    return render(request, 'add_record.html', {'form' : form})

def update_record(request, id):
    if request.user.is_authenticated:
        record = Record.objects.get(id=id)
        form = AddRecordForm(request.POST or None, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, 'Record updated!')
            return redirect('home')
        return render(request, 'update_record.html', {'form' : form })
    else:
        messages.error(request, 'You must log in to update record')
        return redirect('home')



def user_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('home')

