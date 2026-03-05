from django.views.generic import TemplateView


class Index(TemplateView):
    tamplate_name= "website/inicio.html"
    

class Sobre(TemplateView):
    tamplate_name = "website/sobre.html"
# Create your views here.

class Contato(TemplateView):
    template_name = "website/contato.html"