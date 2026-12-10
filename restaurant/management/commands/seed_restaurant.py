from django.core.management.base import BaseCommand
from restaurant.models import MenuItem, StaffMember

MENU_ITEMS = [
    ("Curry Leaf Paneer Tikka", "Starters", 320, "Char-grilled cottage cheese marinated in black pepper and curry leaf paste.", True),
    ("Ghee Roast Mushroom", "Starters", 290, "Button mushrooms tossed with Byadgi chilli masala and cultured ghee.", True),
    ("Pepper Prawns Fry", "Starters", 440, "Coastal prawns seared with crushed Tellicherry pepper and shallots.", False),
    ("Chettinad Chicken Roast", "Mains", 460, "Slow-braised chicken in roasted fennel, star anise, and stone flower.", False),
    ("Malabar Fish Moilee", "Mains", 490, "Seer fish simmered in ginger, green chilli, and first-press coconut milk.", False),
    ("Smoked Brinjal Ennai Kathirikai", "Mains", 340, "Baby eggplants stuffed with toasted sesame, peanut, and tamarind.", True),
    ("Jackfruit Pepper Masala", "Mains", 360, "Tender jackfruit cooked down with caramelized onions and garam masala.", True),
    ("Flaky Malabar Parotta", "Breads & Rice", 110, "Layered griddle flatbread finished with a light brush of ghee.", True),
    ("Lacy Rice Appam", "Breads & Rice", 120, "Fermented rice and coconut hoppers with crisp edges and soft centers.", True),
    ("Seeraga Samba Veg Biryani", "Breads & Rice", 350, "Short-grain aromatic rice steamed with mint, saffron, and vegetables.", True),
    ("Elaneer Payasam", "Desserts & Drinks", 220, "Chilled tender coconut pudding topped with roasted cashews.", True),
    ("Chikmagalur Filter Coffee", "Desserts & Drinks", 110, "Brass-davara decoction frothed with farm milk.", True),
]

STAFF_MEMBERS = [
    ("Meera Sundaram", "Executive Chef", "Leads wood-fire roasting, spice blends, and seasonal tasting menus.", "meera.png"),
    ("Karthik Narayanan", "General Manager", "Oversees dining room pacing, guest care, and service standards.", "karthik.png"),
    ("Ananya Krishnan", "Sous Chef", "Runs the tiffin griddle, appam station, and daily prep checks.", "ananya.png"),
    ("Rohan Deshmukh", "Beverage Director", "Curates filter coffee roasts, kokum coolers, and spice infusions.", "rohan.png"),
    ("Divya Balasubramanian", "Pastry & Mithai Lead", "Prepares jaggery payasam, mysore pak, and cardamom tarts.", "divya.png"),
    ("Siddharth Menon", "Operations & Supply Lead", "Manages farm sourcing, cold-chain checks, and vendor schedules.", "siddharth.png"),
]


class Command(BaseCommand):
    help = "Seed 12 menu items and 6 administration team members."

    def handle(self, *args, **options):
        if MenuItem.objects.count() == 0:
            MenuItem.objects.bulk_create(
                [
                    MenuItem(name=n, category=c, price_inr=p, description=d, is_veg=v)
                    for n, c, p, d, v in MENU_ITEMS
                ]
            )
        if StaffMember.objects.count() == 0:
            StaffMember.objects.bulk_create(
                [
                    StaffMember(name=n, designation=des, bio=b, photo_filename=img)
                    for n, des, b, img in STAFF_MEMBERS
                ]
            )
        self.stdout.write(
            self.style.SUCCESS(
                f"Ready: {MenuItem.objects.count()} menu items, {StaffMember.objects.count()} staff members."
            )
        )
