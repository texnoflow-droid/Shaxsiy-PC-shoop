from django import forms
from .models import Computer

class ComputerForm(forms.ModelForm):
    class Meta:
        model = Computer
        fields = ['name', 'brand', 'price', 'processor', 'ram', 'storage', 'gpu', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Kompyuter nomini kiriting'
            }),
            'brand': forms.Select(attrs={
                'class': 'form-control'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Narxni kiriting',
                'step': '0.01',
                'min': '0'
            }),
            'processor': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masalan: Intel Core i5-12400'
            }),
            'ram': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'RAM miqdorini kiriting',
                'min': '1'
            }),
            'storage': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Xotira miqdorini kiriting',
                'min': '1'
            }),
            'gpu': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masalan: NVIDIA GeForce RTX 3060'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Qo\'shimcha ma\'lumotlar...'
            }),
        }
        labels = {
            'name': 'Kompyuter nomi',
            'brand': 'Brend',
            'price': 'Narx ($)',
            'processor': 'Protsessor',
            'ram': 'RAM (GB)',
            'storage': 'Xotira (GB)',
            'gpu': 'Grafik karta',
            'description': 'Tavsif',
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise forms.ValidationError('Narx 0 dan katta bo\'lishi kerak.')
        return price

    def clean_ram(self):
        ram = self.cleaned_data.get('ram')
        if ram <= 0:
            raise forms.ValidationError('RAM 0 dan katta bo\'lishi kerak.')
        return ram

    def clean_storage(self):
        storage = self.cleaned_data.get('storage')
        if storage <= 0:
            raise forms.ValidationError('Xotira 0 dan katta bo\'lishi kerak.')
        return storage
