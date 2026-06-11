from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product, Service, BlogPost, ContactLead
from .forms import ContactForm

def home_view(request):
    """
    Renders the company landing homepage.
    Displays hero slide panels, lists products and services, recent news,
    and processes contact lead submissions.
    """
    products = Product.objects.all()
    services = Service.objects.all()
    recent_posts = BlogPost.objects.all()[:3]  # Show top 3 recent posts
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your business inquiry has been successfully submitted. We will contact you shortly.")
            # Redirect to home with a clean query string to prevent form resubmission on refresh
            return redirect('home')
    else:
        form = ContactForm()

    context = {
        'products': products,
        'services': services,
        'recent_posts': recent_posts,
        'form': form
    }
    return render(request, 'portal/home.html', context)


def product_detail_view(request, slug):
    """Renders details for a specific software product (e.g. Smart Hospital)."""
    product = get_object_or_404(Product, slug=slug)
    # Load other products for sidebar recommendation links
    other_products = Product.objects.exclude(id=product.id)[:5]
    
    context = {
        'product': product,
        'other_products': other_products
    }
    return render(request, 'portal/product_detail.html', context)


def service_detail_view(request, slug):
    """Renders details for a specific IT service (e.g. Odoo Customization)."""
    service = get_object_or_404(Service, slug=slug)
    other_services = Service.objects.exclude(id=service.id)[:5]
    
    context = {
        'service': service,
        'other_services': other_services
    }
    return render(request, 'portal/service_detail.html', context)


def blog_list_view(request):
    """Renders a chronological feed of all company blog posts."""
    posts = BlogPost.objects.all()
    return render(request, 'portal/blog_list.html', {'posts': posts})


def blog_detail_view(request, slug):
    """Renders a single detailed blog article page."""
    post = get_object_or_404(BlogPost, slug=slug)
    other_posts = BlogPost.objects.exclude(id=post.id)[:3]
    
    context = {
        'post': post,
        'other_posts': other_posts
    }
    return render(request, 'portal/blog_detail.html', context)
