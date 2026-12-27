from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
<<<<<<< HEAD
=======
from django.utils import timezone
from django.utils.text import slugify
from django.utils.html import strip_tags
from ckeditor_uploader.fields import RichTextUploadingField
>>>>>>> temp-branch


MEDIA_TYPE_CHOICES = [
    ("image", "Image"),
    ("video", "Video"),
]

VIDEO_EXTENSIONS = ["mp4", "webm", "ogg"]
MAX_VIDEO_SIZE = 50 * 1024 * 1024  # 50 MB


def validate_video_upload(value):
    """Allow browser-friendly videos up to 50 MB."""
    FileExtensionValidator(allowed_extensions=VIDEO_EXTENSIONS)(value)

    if value.size > MAX_VIDEO_SIZE:
        raise ValidationError("Video file must be 50 MB or smaller.")

    content_type = getattr(value.file, "content_type", "")
    if content_type and content_type not in {"video/mp4", "video/webm", "video/ogg"}:
        raise ValidationError("Upload an MP4, WebM, or OGG video.")


def validate_single_media(instance, type_field, image_field, video_field, required=False):
    """Ensure the selected media exists and image/video are not both stored."""
    media_type = getattr(instance, type_field)
    image = getattr(instance, image_field)
    video = getattr(instance, video_field)
    errors = {}

    if image and video:
        errors[video_field] = "Keep only one file: either an image or a video."

    selected_file = video if media_type == "video" else image
    selected_field = video_field if media_type == "video" else image_field
    if required and not selected_file:
        errors[selected_field] = f"Upload a {media_type} for the selected media type."

    if errors:
        raise ValidationError(errors)


class SiteSettings(models.Model):
    """Global site info shown in topbar, header, footer, reservation section.
    Only one row is used (singleton) — edit it from the admin panel."""

    site_name = models.CharField(max_length=100, default="Torque Tales")
    tagline = models.CharField(max_length=200, default="Amazing & Delicious Food")

    logo = models.ImageField(upload_to="site/", blank=True, null=True)
    favicon = models.ImageField(upload_to="site/", blank=True, null=True)

    address = models.CharField(max_length=255, default="Restaurant St, Delicious City, London 9578, UK")
    open_hours = models.CharField(max_length=100, default="Daily : 8.00 am to 10.00 pm")
    phone = models.CharField(max_length=30, default="+1 123 456 7890")
    phone_link = models.CharField(max_length=30, default="+11234567890", help_text="Digits only, used for tel: link")
    email = models.EmailField(default="booking@restaurant.com")

    navbar_open_hours = models.CharField(max_length=100, default="Open: 9.30 am - 2.30pm")
    booking_phone = models.CharField(max_length=30, default="+88-123-123456")
    booking_phone_link = models.CharField(max_length=30, default="+88123123456")

    reservation_lunch_time = models.CharField(max_length=100, default="Monday to Sunday, 11.00 am - 2.30pm")
    reservation_dinner_time = models.CharField(max_length=100, default="Monday to Sunday, 05.00 pm - 10.00pm")

    footer_background = models.ImageField(upload_to="site/", blank=True, null=True)
    footer_open_hours = models.CharField(max_length=100, default="Open : 09:00 am - 01:00 pm")
    newsletter_offer_text = models.CharField(max_length=100, default="Subscribe us & Get 25% Off.")
    copyright_text = models.CharField(max_length=255, default="© 2026 Torque Tales. All Rights Reserved")
<<<<<<< HEAD
=======

    map_embed_url = models.URLField(
        max_length=500, blank=True,
        help_text=(
            "The map shown at the bottom of the home page. This must be the "
            "special EMBED link, not a normal share link (a maps.app.goo.gl "
            "or maps.google.com/... link will not display). To get it: open "
            "Google Maps, search your location, click Share, open the "
            "'Embed a map' tab, click Copy HTML, then paste ONLY the URL "
            "inside src=\"...\" here (starts with https://www.google.com/maps/embed?pb=)."
        ),
    )
    map_link = models.URLField(
        max_length=500, blank=True,
        help_text=(
            "Any normal Google Maps link (e.g. a maps.app.goo.gl share link). "
            "Used for the 'Open in Maps' button on top of the map so visitors "
            "can open it in the Google Maps app."
        ),
    )
>>>>>>> temp-branch

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        # keep this a singleton: always overwrite the first row
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class HeroSlide(models.Model):
    subtitle = models.CharField(max_length=100, help_text="Small text above the title, e.g. 'Traditional & Hygiene'")
    title_line_1 = models.CharField(max_length=100)
    title_line_2 = models.CharField(max_length=100, blank=True)
    text = models.CharField(max_length=255, default="Come with family & feel the joy of mouthwatering food")
    button_text = models.CharField(max_length=50, default="View Our Menu")
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    image = models.ImageField(upload_to="hero/", blank=True, null=True)
    video = models.FileField(
        upload_to="hero/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.order}. {self.title_line_1}"

    def clean(self):
        super().clean()
        validate_single_media(self, "media_type", "image", "video", required=True)


class ServiceCard(models.Model):
    """The 3 cards in the 'We Offer Top Notch' section (Breakfast, Appetizers, Drinks)."""
    title = models.CharField(max_length=100)
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    image = models.ImageField(upload_to="service/", blank=True, null=True)
    video = models.FileField(
        upload_to="service/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        validate_single_media(self, "media_type", "image", "video", required=True)


class ServiceSection(models.Model):
    """The heading/intro text above the service cards."""
    subtitle = models.CharField(max_length=100, default="Flavors For Royalty")
    title = models.CharField(max_length=150, default="We Offer Top Notch")
    text = models.TextField(default="Lorem Ipsum is simply dummy text of the printing and typesetting industry.")

    class Meta:
        verbose_name = "Service Section (heading)"
        verbose_name_plural = "Service Section (heading)"

    def __str__(self):
        return "Service section heading"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class AboutSection(models.Model):
    subtitle = models.CharField(max_length=100, default="Our Story")
    title = models.CharField(max_length=150, default="Every Flavor Tells a Story")
    text = models.TextField(default="Lorem Ipsum is simply dummy text of the printing and typesetting industry.")
    page_hero_background = models.ImageField(
        upload_to="about/", blank=True, null=True,
        help_text="Background photo behind the 'About Us' heading banner at the very top of the /about-us/ page. Leave blank to use the default site banner.",
    )
    call_phone = models.CharField(max_length=30, default="+80 (400) 123 4567")
    call_phone_link = models.CharField(max_length=30, default="+804001234567")
    banner_media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    banner_image = models.ImageField(upload_to="about/", blank=True, null=True)
    banner_video = models.FileField(
        upload_to="about/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )
    small_image = models.ImageField(upload_to="about/", blank=True, null=True)

    class Meta:
        verbose_name = "About Section"
        verbose_name_plural = "About Section"

    def __str__(self):
        return "About section"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()
        validate_single_media(
            self, "banner_media_type", "banner_image", "banner_video", required=False
        )

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class AboutHighlightSection(models.Model):
    """Second content block on the About page (photo on the right, text on the left)."""
    subtitle = models.CharField(max_length=100, default="Torque Tales Moto Cafe")
    title = models.CharField(max_length=150, default="Ride. Eat. Repeat.")
    text = models.TextField(
        default="Torque Tales – Pet-Friendly & Bike-Friendly Café. Come ride in, eat well, and repeat.",
    )
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    image = models.ImageField(upload_to="about/", blank=True, null=True)
    video = models.FileField(
        upload_to="about/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )

    class Meta:
        verbose_name = "About Page: Highlight Section"
        verbose_name_plural = "About Page: Highlight Section"

    def __str__(self):
        return "About page highlight section"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()
        validate_single_media(self, "media_type", "image", "video", required=False)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class OurStorySection(models.Model):
    """The 'Our Story' block on the About page."""
    subtitle = models.CharField(max_length=100, default="Our Story")
    title = models.CharField(max_length=150, default="How Torque Tales Began")
    text = models.TextField(
        default="Lorem Ipsum is simply dummy text of the printing and typesetting industry.",
    )
    image = models.ImageField(upload_to="about/", blank=True, null=True)

    class Meta:
        verbose_name = "About Page: Our Story Section"
        verbose_name_plural = "About Page: Our Story Section"

    def __str__(self):
        return "Our Story section"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class TeamSection(models.Model):
    """Heading/intro text shown above the 'Our Team' cards on the About page."""
    subtitle = models.CharField(max_length=100, default="Our Team")
    title = models.CharField(max_length=150, default="The People Behind Torque Tales")
    text = models.TextField(
        blank=True,
        default="Meet the riders, chefs and hosts who make Torque Tales feel like home.",
    )

    class Meta:
        verbose_name = "About Page: Our Team Section (heading)"
        verbose_name_plural = "About Page: Our Team Section (heading)"

    def __str__(self):
        return "Our Team section heading"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class TeamMember(models.Model):
    """A single team member card shown in the 'Our Team' section."""
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, help_text="e.g. Head Chef, Café Manager")
    photo = models.ImageField(upload_to="team/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Team Member"
        verbose_name_plural = "Team Members"

    def __str__(self):
        return self.name


class SpecialDish(models.Model):
    subtitle = models.CharField(max_length=100, default="Special Dish")
    title = models.CharField(max_length=150, default="Lobster Tortellini")
    text = models.TextField(default="Lorem Ipsum is simply dummy text of the printing and typesetting industry.")
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    banner_image = models.ImageField(upload_to="special-dish/", blank=True, null=True)
    video = models.FileField(
        upload_to="special-dish/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )

    class Meta:
        verbose_name = "Special Dish"
        verbose_name_plural = "Special Dish"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()
        validate_single_media(self, "media_type", "banner_image", "video", required=False)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class MenuItem(models.Model):
    BADGE_CHOICES = [
        ("", "No badge"),
        ("New", "New"),
        ("Seasonal", "Seasonal"),
        ("Hot", "Hot"),
    ]
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="menu/")
    price = models.DecimalField(max_digits=6, decimal_places=2)
    badge = models.CharField(max_length=20, choices=BADGE_CHOICES, blank=True, default="")
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    show_on_homepage = models.BooleanField(
        default=True, help_text="Show this item in the homepage 'Delicious Menu' section.",
    )

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


<<<<<<< HEAD
class Testimonial(models.Model):
    text = models.TextField()
    customer_name = models.CharField(max_length=100)
    avatar = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    background_media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    background_image = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    background_video = models.FileField(
        upload_to="testimonials/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )
=======
class MenuShowcaseItem(models.Model):
    """A single image + heading + description block on the '/menu/' page.
    Multiple items can be added from the admin. They are displayed in
    'order', and the image side alternates automatically: 1st item = image
    on the right, 2nd item = image on the left, and so on.
    """
    heading = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="menu/")
>>>>>>> temp-branch
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Menu Page Section"
        verbose_name_plural = "Menu Page Sections"

    def __str__(self):
        return self.heading


class Testimonial(models.Model):
    RATING_CHOICES = [(i, f"{i} Star{'s' if i != 1 else ''}") for i in range(1, 6)]
    text = models.TextField()
    customer_name = models.CharField(max_length=100)
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    avatar = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    background_media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    background_image = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    background_video = models.FileField(
        upload_to="testimonials/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Customer Review"
        verbose_name_plural = "Customer Reviews"

    def __str__(self):
        return self.customer_name

    def clean(self):
        super().clean()
        validate_single_media(
            self,
            "background_media_type",
            "background_image",
            "background_video",
            required=False,
        )


class Feature(models.Model):
    """'Why Choose Us' cards."""
    title = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="features/")
    text = models.CharField(max_length=255, default="Lorem Ipsum is simply dummy printing and typesetting.")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Event(models.Model):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=100, help_text="e.g. 'Food, Flavour'")
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    image = models.ImageField(upload_to="events/", blank=True, null=True)
    video = models.FileField(
        upload_to="events/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        validate_single_media(self, "media_type", "image", "video", required=True)


class GalleryItem(models.Model):
    title = models.CharField(max_length=150)
    category = models.CharField(
        max_length=80,
        blank=True,
        help_text="Items with the same category appear together under one heading, e.g. Bikes & Rides, Food & Coffee, Café Vibes.",
    )
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES, default="image")
    image = models.ImageField(upload_to="gallery/", blank=True, null=True)
    video = models.FileField(
        upload_to="gallery/videos/", blank=True, null=True,
        validators=[validate_video_upload],
        help_text="MP4, WebM, or OGG. Maximum size: 50 MB.",
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        validate_single_media(self, "media_type", "image", "video", required=True)


class SocialLink(models.Model):
    name = models.CharField(max_length=50, help_text="e.g. Facebook, Instagram")
    url = models.URLField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


class Reservation(models.Model):
    """Saved when a visitor submits the 'Online Reservation' form."""
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    persons = models.CharField(max_length=20)
    reservation_date = models.DateField()
    reservation_time = models.CharField(max_length=20)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.reservation_date}"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-subscribed_at"]

    def __str__(self):
        return self.email


class BlogSection(models.Model):
    """The heading/intro text shown at the top of the Blog page."""
    subtitle = models.CharField(max_length=100, default="Our Blog")
    title = models.CharField(max_length=150, default="Stories, Tips & Updates")
    text = models.CharField(
        max_length=255, blank=True,
        default="Fresh stories from our kitchen, our rides and our community.",
    )
    background_image = models.ImageField(
        upload_to="blog/", blank=True, null=True,
        help_text="Banner image behind the Blog page heading. Leave blank to use the default site banner.",
    )

    class Meta:
        verbose_name = "Blog Section (heading)"
        verbose_name_plural = "Blog Section (heading)"

    def __str__(self):
        return "Blog section heading"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class BlogPost(models.Model):
    """A single blog article. Fully manageable from the admin panel."""
    title = models.CharField(max_length=200)
    slug = models.SlugField(
        max_length=220, unique=True, blank=True,
        help_text="Leave blank to auto-generate from the title.",
    )
    excerpt = models.CharField(
        max_length=300, blank=True,
        help_text="Short summary shown on the blog listing card. Leave blank to auto-fill from content.",
    )
    content = RichTextUploadingField(help_text="Full article. Use the toolbar to format text, add links, or insert images.")
    cover_image = models.ImageField(upload_to="blog/")
    author_name = models.CharField(max_length=100, default="Torque Tales Team")
    published_date = models.DateField(default=timezone.localdate)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-published_date", "order"]
        verbose_name = "Blog Post"
        verbose_name_plural = "Blog Posts"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)[:200] or "post"
            slug = base_slug
            counter = 2
            while BlogPost.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        if not self.excerpt and self.content:
            plain = strip_tags(self.content).strip()
            self.excerpt = (plain[:180] + "…") if len(plain) > 180 else plain
        super().save(*args, **kwargs)
