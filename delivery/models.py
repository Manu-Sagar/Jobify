from django.db import models

# Create your models here.
class User(models.Model):
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    email=models.CharField(max_length=40)
    mobile=models.IntegerField(max_length=12)
    address=models.CharField(max_length=30)
# class Customer(models.Model):
#     username=models.CharField(max_length="50" unique=True)
#     password=models.CharField(max_length="40")
class JobNotification(models.Model):
    EMPLOYMENT_TYPES = (
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Internship', 'Internship'),
    )
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Closed', 'Closed'),
    )

    job_title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    job_description = models.TextField()
    job_role = models.CharField(max_length=150)
    required_skills = models.CharField(max_length=300)
    experience_required = models.CharField(max_length=100)
    job_location = models.CharField(max_length=150)
    employment_type = models.CharField(max_length=50, choices=EMPLOYMENT_TYPES, default='Full-Time')
    salary_package = models.CharField(max_length=100)
    number_of_openings = models.PositiveIntegerField(default=1)
    application_deadline = models.DateField(null=True, blank=True)
    apply_link = models.URLField(max_length=500, blank=True, default='')
    posted_date = models.DateTimeField(auto_now_add=True)
    job_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    company_logo = models.URLField(max_length=500, blank=True, default='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=400&q=80')
    posted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='posted_jobs')
Job = JobNotification


class JobApplication(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE,
        related_name='applications'
    )
    applicant_email = models.CharField(max_length=100)
    applicant_mobile = models.CharField(max_length=15)
    applicant_address = models.CharField(max_length=200)
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=30, default='Pending')


class JobOpening(models.Model):
    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE,
        related_name='openings'
    )
    name = models.CharField(max_length=200)
    picture = models.URLField(max_length=500, blank=True)
    description = models.TextField()
    price = models.PositiveIntegerField()
    vegeterian = models.BooleanField(default=False)

class SavedJob(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_job')
    job = models.ForeignKey(JobNotification, on_delete=models.CASCADE, related_name='saved_by_users')
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'job')
        ordering = ['-saved_at']

    def __str__(self):
        return f"{self.user.username} saved {self.job.job_title}"

class AppliedJob(models.Model):
    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='applied_jobs'
    )

    job = models.ForeignKey(
        JobNotification,
        on_delete=models.CASCADE
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} applied for {self.job.job_title}"