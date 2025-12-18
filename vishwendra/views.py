from django.shortcuts import render
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from django.conf import settings
from contactdetail.models import ContactForm
from ourservice.models import Service, Guard, About


def HomePage(request):
    services = Service.objects.all()
    guards = Guard.objects.all()
    about = About.objects.first()

    return render(request, "index.html", {
        "services": services,
        "guards": guards,
        "about": about,
    })


def about(request):
    about_data = About.objects.first()
    return render(request, "about.html", {"about": about_data})


def service(request):
    services = Service.objects.all()
    return render(request, "service.html", {"services": services})


def guard(request):
    guards = Guard.objects.all()
    return render(request, "guard.html", {"guards": guards})


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('text')

        # Save contact to database
        allData = ContactForm(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        allData.save()

        # Create HTML email content
        html_content = render_to_string('email_template.html', {
            'name': name,
            'email': email,
            'subject': subject,
            'message': message,
        })

        # Plain text fallback
        text_content = (
            f"Dear {name},\n\n"
            "Thank you for contacting Sangam University. "
            "We have received your message and will get back to you soon.\n\n"
            "Best regards,\nSangam University Support Team"
        )

        # Send confirmation email to user
        user_email = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email="vishwendragandharv@gmail.com",
            to=[email],
        )
        user_email.attach_alternative(html_content, "text/html")
        user_email.send(fail_silently=False)

        # Send notification to admin
        admin_subject = f"New Contact Form Submission from {name}"
        admin_message = (
            f"Name: {name}\n"
            f"Email: {email}\n"
            f"Subject: {subject}\n"
            f"Message:\n{message}\n"
        )

        admin_email = EmailMultiAlternatives(
            subject=admin_subject,
            body=admin_message,
            from_email="vishwendragandharv@gmail.com",
            to=["vishwendragandharv@gmail.com"],
        )
        admin_email.send(fail_silently=False)



        return render(request, 'contact.html', {'name': name})

    
    return render(request, 'contact.html')


def single(request):
    return render(request, "single.html")


def blog(request):
    return render(request, "blog.html")