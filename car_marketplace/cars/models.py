from django.db import models
from django.contrib.auth.models import User

class Brand(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Car(models.Model):
    FUEL_CHOICES = [('Petrol', 'Petrol'), ('Diesel', 'Diesel'), ('CNG', 'CNG'), ('EV', 'EV')]
    TRANS_CHOICES = [('Manual', 'Manual'), ('Automatic', 'Automatic')]
    STATUS_CHOICES = [('Available', 'Available'), ('Sold', 'Sold')]

    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    car_model = models.CharField(max_length=100) 
    variant = models.CharField(max_length=100) 
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    km_driven = models.IntegerField()
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    transmission = models.CharField(max_length=20, choices=TRANS_CHOICES)
    owner_number = models.CharField(max_length=50) 
    color = models.CharField(max_length=50)
    registration_city = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Available')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand.name} {self.car_model} ({self.year})"

class CarImage(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='car_images/')

    def __str__(self):
        return f"Image for {self.car.car_model}"