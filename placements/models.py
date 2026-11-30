from django.db import models


class HostOrganization(models.Model):
    organization_name = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    contact_email = models.EmailField()
    industry = models.CharField(max_length=100)

    def __str__(self):
        return self.organization_name


class AttachmentApplication(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    student_name = models.CharField(max_length=150)
    admission_number = models.CharField(max_length=50)
    course = models.CharField(max_length=150)
    host_organization = models.ForeignKey(
        HostOrganization,
        on_delete=models.CASCADE,
        related_name='applications',
    )
    start_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending',
    )

    def __str__(self):
        return f"{self.student_name} ({self.admission_number}) - {self.host_organization.organization_name}"
