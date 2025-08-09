from django.shortcuts import render
from django.views.generic import TemplateView


# Create your views here.

class ShowHome(TemplateView):
    template_name = 'home_module/home-site.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
