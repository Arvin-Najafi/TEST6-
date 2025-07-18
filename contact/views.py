from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.contrib import messages
from .forms import ContactForm

def index(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            cd = form.cleaned_data

            html = render_to_string('contact/emails/contactform.html', cd)

            subject = 'New Inquiry: {}'.format(
                "Quote Request" if cd['inquiry_type'] == 'quote' else "General Inquiry"
            )
            message = f"""
            Name: {cd['name']}
            Email: {cd['email']}
            Message: {cd['content']}
            """

            send_mail(
                subject,
                message,
                'noreply.adlerport@gmail.com',
                ['Najafi.arvo@gmail.com'],
                html_message=html
            )

            messages.success(request, "Your form was submitted successfully!")
            return redirect('index')
    else:
        form = ContactForm()

    return render(request, 'contact/index.html', {'form': form})
