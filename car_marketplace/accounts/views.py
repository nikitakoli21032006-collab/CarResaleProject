from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # Naya user database me save ho jayega
            messages.success(request, 'Account created successfully! You can now login.')
            return redirect('home')  # Account banne ke baad Home page par bhej denge
    else:
        form = UserCreationForm()
        
    return render(request, 'register.html', {'form': form})