from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .forms import EmailForm


def send_email(request):
    if request.method == "POST":
        form = EmailForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']

            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                ['sanvithachopperla2006@gmail.com'],  # change this
                fail_silently=False,
            )

            return render(request, 'success.html')
    else:
        form = EmailForm()

    return render(request, 'email_form.html', {'form': form})

# Create your views here.
