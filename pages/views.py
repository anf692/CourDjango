from django.shortcuts import render
from .models import Contact

# Create your views here.
def home(request):
    context={
        'nom': 'Assane',
        'ages': 25,
        'couleurs': ['Rouge', 'Vert', 'Bleu'],
        'est_etudiant': True
    }
    return render(request, 'index.html', context)

def contact(request):
    return render(request, 'contact.html')


def apropos(request):
    return render(request, 'apropos.html')


def message(request):
    message = Contact.objects.all()
    context = {
        'message': message
    }
    return render(request, 'pages/message.html', context)