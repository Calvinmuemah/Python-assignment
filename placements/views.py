from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import AttachmentApplicationForm
from .models import AttachmentApplication, HostOrganization


def host_organization_list(request):
    """Retrieve all host organizations from the database and render them."""
    organizations = HostOrganization.objects.all()
    return render(
        request,
        'placements/host_organization_list.html',
        {'organizations': organizations},
    )


def apply_attachment(request, org_id=None):
    """
    Process GET and POST requests for submitting an attachment application.
    Pre-selects the host organization when org_id is provided in the URL.
    """
    selected_org = None
    if org_id is not None:
        selected_org = get_object_or_404(HostOrganization, pk=org_id)

    if request.method == 'POST':
        form = AttachmentApplicationForm(request.POST)
        if form.is_valid():
            application = form.save()
            messages.success(
                request,
                f"Application submitted successfully for {application.host_organization.organization_name}! "
                f"Current status: {application.status}.",
            )
            return redirect('placements:application_list')
    else:
        initial_data = {'host_organization': selected_org} if selected_org else None
        form = AttachmentApplicationForm(initial=initial_data)

    return render(
        request,
        'placements/application_form.html',
        {
            'form': form,
            'selected_org': selected_org,
        },
    )


def application_list(request):
    """Allow students to view and track the status of attachment applications."""
    admission_query = request.GET.get('admission_number', '').strip()
    if admission_query:
        applications = AttachmentApplication.objects.select_related('host_organization').filter(
            admission_number__icontains=admission_query
        )
    else:
        applications = AttachmentApplication.objects.select_related('host_organization').all()

    return render(
        request,
        'placements/application_list.html',
        {
            'applications': applications,
            'admission_query': admission_query,
        },
    )
