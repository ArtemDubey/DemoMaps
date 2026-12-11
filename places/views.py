from django.shortcuts import redirect, render

from .models import Location

INITIAL_LOCATIONS = [
    {
        "name": "Ivano-Frankivsk City Hall",
        "category": "Landmark",
        "description": "A historic city hall in the heart of the city, now home to the Museum of History.",
        "lat": 48.9226,
        "lng": 24.7111,
    },
    {
        "name": "Shevchenko Park",
        "category": "Park",
        "description": "A popular green space with walking paths, a lake, and recreational areas.",
        "lat": 48.9155,
        "lng": 24.7047,
    },
    {
        "name": "Potocki Palace",
        "category": "Historic site",
        "description": "The remains of a 17th-century palace complex associated with the city's founders.",
        "lat": 48.9228,
        "lng": 24.7068,
    },
    {
        "name": "Cathedral of the Holy Resurrection",
        "category": "Religious site",
        "description": "A landmark Greek Catholic cathedral located near the central square.",
        "lat": 48.9227,
        "lng": 24.7092,
    },
    {
        "name": "Bastion",
        "category": "Historic site",
        "description": "A restored section of the city's old defensive fortifications with shops and galleries.",
        "lat": 48.9205,
        "lng": 24.7103,
    },
]


def map_page(request):
    if request.method == "POST":
        name = (request.POST.get("name") or "").strip()
        category = (request.POST.get("category") or "").strip()
        description = (request.POST.get("description") or "").strip()
        lat_raw = request.POST.get("lat")
        lng_raw = request.POST.get("lng")

        if name and category and lat_raw and lng_raw:
            try:
                lat = float(lat_raw)
                lng = float(lng_raw)
                Location.objects.create(
                    name=name,
                    category=category,
                    description=description,
                    lat=lat,
                    lng=lng,
                )
            except ValueError:
                pass

        return redirect("map_page")
    if not Location.objects.exists():
        Location.objects.bulk_create([Location(**item) for item in INITIAL_LOCATIONS])

    locations = list(
        Location.objects.order_by("id").values(
            "id", "name", "category", "description", "lat", "lng"
        )
    )
    return render(request, "places/index.html", {"locations": locations})