from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import DatabaseError
from .models import EngineRegistry, InboundConnection


def render_portfolio_dashboard(request):
    """
    Renders the portfolio dashboard and handles contact submissions
    without crashing if the underlying database is read-only.
    """
    if request.method == "POST":
        client_identity = (request.POST.get('client_identity') or '').strip()
        client_mail = (request.POST.get('client_mail') or '').strip()
        secure_message = (request.POST.get('secure_message') or '').strip()

        if client_identity and client_mail and secure_message:
            try:
                InboundConnection.objects.create(
                    sender_identity=client_identity,
                    sender_email=client_mail,
                    transmitted_payload=secure_message
                )
                messages.success(request, "Transmission Successful. Secure route established.")
            except DatabaseError:
                messages.error(
                    request,
                    "Database is currently read-only on serverless hosting. Please email directly."
                )
            return redirect('portfolio_root')
        else:
            messages.error(request, "Payload corrupt. Verification failed.")

    try:
        registered_subsystems = list(EngineRegistry.objects.all().order_by('-registered_on'))
    except DatabaseError:
        registered_subsystems = []

    system_capabilities = [
        {"name": "Python/Django Stack", "level": 94},
        {"name": "REST API Architecture", "level": 88},
        {"name": "NLP / LLM Integration", "level": 85},
        {"name": "Database Optimisation", "level": 80}
    ]

    context = {
        'subsystems': registered_subsystems,
        'capabilities': system_capabilities
    }
    return render(request, 'index.html', context)