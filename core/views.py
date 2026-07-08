from django.shortcuts import render
from django.utils import timezone


# Static content for the editorial home page. Kept here so templates stay clean
# and the data is easy to tweak without touching markup.
TIMELINE = [
    {"title": "Tax Seminar", "date": "22 September 2025"},
    {"title": "Job Fair", "date": "3 Oktober 2025"},
    {"title": "Career Visit", "date": "24 Oktober 2025"},
    {"title": "Workshop", "date": "31 Oktober 2025"},
    {"title": "Job Fair Ends", "date": "15 Desember 2025"},
]

TESTIMONIALS = [
    {
        "name": "M. Andoko, M.M., CFP, QWP, AEPP",
        "role": "Founder & CEO OneShildt Financial Planning",
        "quote": (
            "Fiscal Career Week sangat bermanfaat untuk mahasiswa sebagai pintu masuk "
            "dalam mengenal industri dan praktisi di bidangnya masing-masing."
        ),
    },
    {
        "name": "Drs. Iman Santoso, M.Si.",
        "role": "Partner Tax Services EY",
        "quote": (
            "The Fiscal Career Week that I attended last year was quite impressive, "
            "the students were very enthusiastic to ask about their future career."
        ),
    },
    {
        "name": "Faqih",
        "role": "Managing Partner KOSTAF FIA UI 2025",
        "quote": (
            "Job Fair Fiscal Career Week adalah salah satu acara yang paling saya "
            "nantikan. Benar-benar jadi wadah yang tepat untuk mencari peluang magang."
        ),
    },
]

SPONSORS = ["EY", "OneShildt", "KOSTAF FIA UI", "PT Cerdas Keuangan", "Universitas Indonesia"]


def home(request):
    return render(
        request,
        "core/home.html",
        {
            "timeline": TIMELINE,
            "testimonials": TESTIMONIALS,
            "sponsors": SPONSORS,
            "year": timezone.now().year,
        },
    )


def main_event(request):
    return render(request, "core/main_event.html", {"timeline": TIMELINE})


def pre_event(request):
    return render(request, "core/pre_event.html")
