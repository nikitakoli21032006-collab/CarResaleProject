from django.shortcuts import render, get_object_or_404
from .models import Car

def home(request):
    # Sabse pehle saari available cars nikalenge
    cars = Car.objects.filter(status='Available').order_by('-created_at')
    
    # Check karenge ki kya user ne search box me kuch type kiya hai?
    search_query = request.GET.get('search')
    if search_query:
        # Agar haan, toh sirf wo cars dikhayenge jinke model me wo naam ho
        cars = cars.filter(car_model__icontains=search_query)
        
    return render(request, 'home.html', {'cars': cars})

def car_detail(request, car_id):
    # Ye specific car ki details layega
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'car_detail.html', {'car': car})


from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from .forms import CarForm
from .models import CarImage

# @login_required ka matlab hai bina login kiye koi is page par nahi aa sakta
@login_required(login_url='login')
def add_car(request):
    if request.method == 'POST':
        # form me data aur files (photos) dono aayengi
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            # Form save karo par abhi database me commit mat karo
            car = form.save(commit=False)
            # Jis user ne login kiya hai, use is car ka seller bana do
            car.seller = request.user
            car.save() # Ab database me save kar do
            
            # Agar user ne photo upload ki hai, toh use CarImage table me save karo
            image = request.FILES.get('image')
            if image:
                CarImage.objects.create(car=car, image=image)
                
            return redirect('home') # Car add hone ke baad home page par bhej do
    else:
        form = CarForm()
        
    return render(request, 'add_car.html', {'form': form})