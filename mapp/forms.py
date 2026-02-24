from django import forms
from .models import Movie


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['name', 
                 'description', 
                 'rating', 
                 'genders', 
                 'company', 
                 'image', 
                 'premiere'
                ]

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'Pelicula'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder':'Sinopsis'}),
            'rating': forms.Select(attrs={'class': 'form-control', 'placeholder':'Rating'}),
            'genders': forms.SelectMultiple(attrs={'class': 'form-control', 'placeholder':'Generos'}),
            'company': forms.Select(attrs={'class': 'form-control', 'placeholder':'Compañia'}),
            'premiere': forms.NumberInput(attrs={'class': 'form-control', 'placeholder':'Año Estreno'}),
        }

        labels = {
            'name': 'Titulo',
            'description': 'Sinopsis',
        }