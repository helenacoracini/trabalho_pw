from django.views.generic import TemplateView


class Index(TemplateView):
    template_name= "website/inicio.html"
    

class Sobre(TemplateView):
    template_name = "website/sobre.html"
# Create your views here.

class Contato(TemplateView):
    template_name = "website/contato.html"