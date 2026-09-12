from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import (
    SiteSettings, HeroSlide, ServiceCard, ServiceSection, AboutSection,
    AboutHighlightSection, OurStorySection, TeamSection, TeamMember,
    SpecialDish, MenuItem, MenuShowcaseItem, Testimonial, Feature, Event, GalleryItem, SocialLink,
    Reservation, NewsletterSubscriber, BlogSection, BlogPost,
)


def index(request):
    if request.method == "POST":
        form_type = request.POST.get("form_type")

        if form_type == "reservation":
            try:
                Reservation.objects.create(
                    name=request.POST.get("name", "").strip(),
                    phone=request.POST.get("phone", "").strip(),
                    persons=request.POST.get("person", "").strip(),
                    reservation_date=request.POST.get("reservation-date") or None,
                    reservation_time=request.POST.get("time", "").strip(),
                    message=request.POST.get("message", "").strip(),
                )
                messages.success(request, "Thanks! Your table reservation request has been received.")
            except Exception:
                messages.error(request, "Sorry, something went wrong with your reservation. Please check the form and try again.")
            return redirect(request.path + "#reservation")

        if form_type == "newsletter":
            email = request.POST.get("email_address", "").strip()
            if email:
                NewsletterSubscriber.objects.get_or_create(email=email)
                messages.success(request, "You're subscribed! Thanks for joining our newsletter.")
            return redirect(request.path + "#top")

    context = {
        "site": SiteSettings.load(),
        "hero_slides": HeroSlide.objects.filter(is_active=True),
        "service_section": ServiceSection.load(),
        "service_cards": ServiceCard.objects.filter(is_active=True),
        "about": AboutSection.load(),
        "special_dish": SpecialDish.load(),
        "menu_items": MenuItem.objects.filter(is_active=True, show_on_homepage=True),
        "testimonials": Testimonial.objects.filter(is_active=True),
        "features": Feature.objects.filter(is_active=True),
        "events": Event.objects.filter(is_active=True),
        "social_links": SocialLink.objects.filter(is_active=True),
    }
    return render(request, "website/index.html", context)


def gallery(request):
    sections = {}
    for item in GalleryItem.objects.filter(is_active=True):
        section_name = item.category.strip() or "Café Moments"
        sections.setdefault(section_name, []).append(item)

    context = {
        "site": SiteSettings.load(),
        "gallery_sections": [
            {"title": title, "items": items}
            for title, items in sections.items()
        ],
        "social_links": SocialLink.objects.filter(is_active=True),
    }
    return render(request, "website/gallery.html", context)


def menu(request):
    return render(request, "website/menu.html", {
        "site": SiteSettings.load(),
        "menu_showcase_items": MenuShowcaseItem.objects.filter(is_active=True),
        "social_links": SocialLink.objects.filter(is_active=True),
    })


def about(request):
    return render(request, "website/about.html", {
        "site": SiteSettings.load(),
        "about": AboutSection.load(),
        "about_highlight": AboutHighlightSection.load(),
        "our_story": OurStorySection.load(),
        "team_section": TeamSection.load(),
        "team_members": TeamMember.objects.filter(is_active=True),
        "features": Feature.objects.filter(is_active=True),
        "social_links": SocialLink.objects.filter(is_active=True),
    })


def blog(request):
    return render(request, "website/blog.html", {
        "site": SiteSettings.load(),
        "blog_section": BlogSection.load(),
        "posts": BlogPost.objects.filter(is_active=True),
        "social_links": SocialLink.objects.filter(is_active=True),
    })


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_active=True)
    related_posts = BlogPost.objects.filter(is_active=True).exclude(pk=post.pk)[:3]
    return render(request, "website/blog_detail.html", {
        "site": SiteSettings.load(),
        "post": post,
        "related_posts": related_posts,
        "social_links": SocialLink.objects.filter(is_active=True),
    })


def contact(request):
    if request.method == "POST" and request.POST.get("form_type") == "reservation":
        try:
            Reservation.objects.create(
                name=request.POST.get("name", "").strip(),
                phone=request.POST.get("phone", "").strip(),
                persons=request.POST.get("person", "").strip(),
                reservation_date=request.POST.get("reservation-date") or None,
                reservation_time=request.POST.get("time", "").strip(),
                message=request.POST.get("message", "").strip(),
            )
            messages.success(request, "Thanks! Your table reservation request has been received.")
        except Exception:
            messages.error(request, "Sorry, something went wrong. Please check the form and try again.")
        return redirect("contact")

    return render(request, "website/contact.html", {
        "site": SiteSettings.load(),
        "social_links": SocialLink.objects.filter(is_active=True),
    })
