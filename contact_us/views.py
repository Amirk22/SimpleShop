from django.shortcuts import render ,redirect
from django.views import View
from .forms import ContactForm


# Create your views here.



class ContactUSView(View):
    def get(self, request):
        form = ContactForm()
        return render(request,'contact_us/contact_us.html',{'contact_form':form})
    def post(self, request):
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home_page')
        return render(request,'contact_us/contact_us.html',{'contact_form':form})

