from django import forms
from .models import Car

class CarForm(forms.ModelForm):
    # Ek alag se field banayenge car ki photo upload karne ke liye
    image = forms.ImageField(required=False, label="Car Photo")

    class Meta:
        model = Car
        # Hum 'seller' aur 'status' user se nahi mangenge. 
        # Seller wo hoga jo login hai, aur status default 'Available' rahega.
        exclude = ['seller', 'status'] 
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Form ko thoda sundar (Bootstrap) banane ke liye sabhi fields me class add kar rahe hain
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control mb-3'