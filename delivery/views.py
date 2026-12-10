from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import User, JobNotification, JobApplication, JobOpening, SavedJob
def index(request):
    return render(request,'delivery/index.html')

def open_signup(request):
    return render(request,'delivery/signup.html')
def signup(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        mobile=request.POST.get('mobile')
        address=request.POST.get('address')
        try:
            User.objects.get(username=username)
            return HttpResponse("Duplicate Username")
        except:
            User.objects.create(
                username=username,
                password=password,
                email=email,
                mobile=mobile,
                address=address
            )
    return render(request,"delivery/signin.html")
def open_signin(request):
    return render(request,"delivery/signin.html")

def signin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            User.objects.get(username=username, password=password)

            if username.lower() == "admin":
                return render(request, "delivery/admin_home.html")

            else:
                jobs = JobNotification.objects.all()
                
                return render(
                    request,
                    "delivery/JobSeeker_home.html",
                    {
                        'jobs': jobs,
                        'username': username
                    }
                )

        except User.DoesNotExist:
            return HttpResponse("Please SignUp before signin")

def signout(request):
    request.session.flush()
    return redirect('open_signin')
def open_add_job(request):
    return render( request, 'delivery/add_job.html')

def add_job(request):
    if request.method == 'POST':
        job_title = request.POST.get('job_title', '').strip() or request.POST.get('name', '').strip()
        company_name = request.POST.get('company_name', '').strip() or request.POST.get('name', '').strip()
        job_description = request.POST.get('job_description', '').strip() or 'Exciting opportunity to work with our team.'
        job_role = request.POST.get('job_role', '').strip() or request.POST.get('cuisine', '').strip() or 'Developer'
        required_skills = request.POST.get('required_skills', '').strip() or 'Problem Solving, Communication'
        experience_required = request.POST.get('experience_required', '').strip() or '0-2 years'
        job_location = request.POST.get('job_location', '').strip() or 'Remote / Bangalore'
        employment_type = request.POST.get('employment_type', 'Full-Time').strip()
        salary_package = request.POST.get('salary_package', '').strip() or 'Competitive'
        number_of_openings = request.POST.get('number_of_openings', '1').strip()
        application_deadline= request.POST.get('application_deadline', '').strip()
        apply_link = request.POST.get('apply_link', '').strip() or '#'
        job_status = request.POST.get('job_status', 'Active').strip()
        company_logo = request.POST.get('company_logo', '').strip() or request.POST.get('picture', '').strip()

        try:
            JobNotification.objects.get(company_name=company_name)
            return HttpResponse("Duplicate company name!")
        except JobNotification.DoesNotExist:
            JobNotification.objects.create(
            job_title=job_title,
            company_name=company_name,
            job_description=job_description,
            job_role=job_role,
            required_skills=required_skills,
            experience_required=experience_required,
            job_location=job_location,
            employment_type=employment_type,
            salary_package=salary_package,
            number_of_openings=number_of_openings,
            application_deadline=application_deadline,
            apply_link=apply_link)
        return HttpResponse("Job Notification Added Successfully")
    return render(request,'delivery/admin_home.html')

def admin_home(request):
    return render(request,'delivery/admin_home.html')
def show_job(request):
    jobs=JobNotification.objects.all()
    return render(request,'delivery/show_job.html',{'jobList':jobs})
def open_update_job(request,job_id):
    try:
        job=JobNotification.objects.get(id=job_id)
        return render(request,'delivery/update_job.html',{'job':job})
    except JobNotification.DoesNotExist:
        return HttpResponse("Job Not Found")

def update_job(request,job_id):
    try:
        job=JobNotification.objects.get(id=job_id)
        if request.method == 'POST':
            job.job_title = request.POST.get('job_title')
            job.company_name = request.POST.get('company_name')
            job.job_description = request.POST.get('job_description')
            job.job_role = request.POST.get('job_role')
            job.required_skills = request.POST.get('required_skills')
            job.experience_required = request.POST.get('experience_required')
            job.job_location = request.POST.get('job_location')
            job.employment_type = request.POST.get('employment_type')
            job.salary_package = request.POST.get('salary_package')
            job.number_of_openings = request.POST.get('number_of_openings')
            job.application_deadline = request.POST.get('application_deadline')
            job.apply_link = request.POST.get('apply_link')
            job.save()
            return render(request,'delivery/show_job.html',{"job":job})
    except JobNotification.DoesNotExist:
        return HttpResponse("Job Not Found")

def delete_job(request, job_id,):
    try:
        job=JobNotification.objects.get(id=job_id)
        job.delete()
        return redirect('show_job')
    except JobNotification.DoesNotExist:
        return HttpResponse("Job Not Found")


def manage_openings(request, job_id):
    try:
        job = JobNotification.objects.get(id=job_id)

        applications = JobApplication.objects.filter(job=job)

        itemList = JobOpening.objects.filter(job=job)

        return render(
            request,
            'delivery/manage_openings.html',
            {
                'job': job,
                'applications': applications,
                'itemList': itemList
            }
        )

    except JobNotification.DoesNotExist:
        return HttpResponse("Job Not Found")

def job_seeker_home(request,username):
    job=JobNotification.objects.all()
    return render(request,'delivery/JobSeeker_home.html',{"job":job,"username":username})

def add_job_openings(request, job_id):
    try:
        job = JobNotification.objects.get(id=job_id)

        if request.method == 'POST':

            name = request.POST.get('name')
            description = request.POST.get('description')
            price = request.POST.get('price')
            vegeterian = request.POST.get('vegeterian') == 'on'
            picture = request.POST.get('picture')

            JobOpening.objects.create(
                job=job,
                name=name,
                description=description,
                price=price,
                vegeterian=vegeterian,
                picture=picture
            )

            return redirect('open_manage_openings', job_id=job.id)

        return redirect('open_manage_openings', job_id=job.id)

    except JobNotification.DoesNotExist:
        return HttpResponse("Job Not Found")
def job_details(request, job_id, username):
    job = get_object_or_404(JobNotification, id=job_id)

    return render(request, 'delivery/job_details.html',  {
        'job': job,
        'username': username,
    })

def save_job(request, job_id, username):
    job = get_object_or_404(JobNotification, id=job_id)
    customer = get_object_or_404(User, username=username)

    SavedJob.objects.get_or_create(
        user=customer,
        job=job
    )

    return redirect('saved_job', username=username)


def saved_job(request,username):
    customer=get_object_or_404(User,username=username)
    saved_job=customer.saved_job.all()

    return render(request,'delivery/saved_job.html',{'saved_job':saved_job,'username':username})

def remove_saved_job(request, saved_id, username):
    saved_job = get_object_or_404(SavedJob, id=saved_id)
    saved_job.delete()
    return redirect('saved_job', username=username)

def apply_job(request, job_id, username):
    customer = get_object_or_404(User, username=username)
    job = get_object_or_404(JobNotification, id=job_id)

    # Check if the job has already been applied for by the customer
    if SavedJob.objects.filter(customer=customer, job=job).exists():
        return HttpResponse("You have already applied for this job.")

    # Create a new SavedJob entry to represent the application
    SavedJob.objects.create(customer=customer, job=job)

    return redirect('job_seeker_home', username=username)

def application_history(request, username):
    customer = get_object_or_404(User, username=username)

    applied_jobs = customer.saved_job.all()

    return render(
        request,
        'delivery/applications.html',
        {
            'applied_jobs': applied_jobs,
            'username': username
        }
    )