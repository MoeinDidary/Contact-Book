from django.contrib.auth import logout
from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from contact_module.forms import ContactForm
from contact_module.models import Contact


@method_decorator(login_required, name='dispatch')
class ShowContactForm(View):
    def get(self, request):
        contact_form = ContactForm()
        context = {
            'contact_form': contact_form
        }
        return render(request, 'contact_module/contact_form.html', context)

    def post(self, request):
        contact_form = ContactForm(request.POST)
        if contact_form.is_valid():
            username = contact_form.cleaned_data['username']
            phone = contact_form.cleaned_data['phone']

            Contact.objects.create(
                owner=request.user,
                username=username,
                phone=phone
            )

            return redirect('show_contact-list')

        context = {
            'contact_form': contact_form
        }
        return render(request, 'contact_module/contact_form.html', context)


@method_decorator(login_required, name='dispatch')
class ShowContactList(View):
    def get(self, request):
        contacts = Contact.objects.filter(owner=request.user)
        context = {
            'contacts': contacts
        }
        return render(request, 'contact_module/contact_list.html', context)

