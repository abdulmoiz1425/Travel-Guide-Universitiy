"""
Run: python seed_data.py
Seeds regions, destination types, and 12 destinations with local images.
"""
import os
import shutil
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_guide.settings')
django.setup()

from django.conf import settings as django_settings

from destinations.models import Region, DestinationType, Destination

# Regions
regions_data = [
    ('Northern Areas',       'Gilgit-Baltistan and Azad Kashmir — home to the world\'s highest peaks.'),
    ('Punjab',               'Pakistan\'s most populous province — cradle of Mughal heritage.'),
    ('Sindh',                'Rich in ancient civilizations and the vibrant city of Karachi.'),
    ('Khyber Pakhtunkhwa',   'Rugged mountains, lush valleys, and rich Pashtun culture.'),
    ('Balochistan',          'Vast deserts, dramatic coastlines, and juniper forests.'),
]
regions = {}
for name, desc in regions_data:
    r, _ = Region.objects.get_or_create(name=name, defaults={'description': desc})
    regions[name] = r
print(f'Regions: {Region.objects.count()}')

# Types
types_data = ['Natural', 'Historical', 'Cultural']
types = {}
for t in types_data:
    obj, _ = DestinationType.objects.get_or_create(name=t)
    types[t] = obj
print(f'Types: {DestinationType.objects.count()}')

# Destinations
IMAGE_MAP = {
    'Hunza Valley':                  'hunza.jpg',
    'Lahore — City of Gardens':      'lahore.jpg',
    'Fairy Meadows':                 'fairy-meadows.jpg',
    'Mohenjo-daro':                  'mohenjo-daro.jpg',
    'Swat Valley':                   'swat.jpg',
    'Karachi — City of Lights':      'karachi.jpg',
    'Skardu':                        'skardu.jpg',
    'Naran & Kaghan Valley':         'naran.jpg',
    'Taxila — Gandhara Ruins':       'taxila.jpg',
    'Quetta & Ziarat':               'quetta.jpg',
    'Islamabad & Margalla Hills':    'islamabad.jpg',
    'Badshahi Mosque':               'badshahi.jpg',
}

destinations_data = [
    {
        'name': 'Hunza Valley',
        'region': 'Northern Areas',
        'type': 'Natural',
        'short_description': 'A breathtaking valley surrounded by towering peaks, ancient forts, and vibrant apricot orchards.',
        'full_description': 'Hunza Valley is one of the most spectacular destinations in the world, located in the Gilgit-Baltistan region of northern Pakistan. Surrounded by towering peaks including Rakaposhi (7,788m) and Ultar Sar (7,388m), the valley is a paradise for trekkers and nature lovers.\n\nThe people of Hunza, known as Hunzakuts, are famous for their longevity and vibrant culture. The valley transforms dramatically with the seasons — white in winter and a sea of pink blossoms in spring.\n\nThe Karakoram Highway passes through Hunza and connects Pakistan with China through the Khunjerab Pass at 4,693m.',
        'highlights': 'Baltit Fort — 700-year-old fortress with panoramic views\nAttabad Lake — stunning turquoise lake\nRakaposhi Viewpoint — breathtaking glacier views\nEagle\'s Nest — panoramic Karakoram views\nGanish Village — one of the oldest Silk Road settlements\nKhunjerab Pass — world\'s highest paved border at 4,693m',
        'best_time_to_visit': 'April–May (spring blossoms), June–August (trekking season), September–October (golden autumn)',
        'travel_tips': 'Carry CNIC/Passport — multiple security checkpoints on KKH\nDownload offline maps before traveling — network is limited\nPack warm clothing even in summer — nights drop below 5°C\nAcclimatize slowly — altitude sickness is common\nBook NATCO bus from Gilgit to Karimabad (~3 hrs)',
        'latitude': 36.3167, 'longitude': 74.6500, 'is_featured': True,
    },
    {
        'name': 'Lahore — City of Gardens',
        'region': 'Punjab',
        'type': 'Historical',
        'short_description': 'Pakistan\'s cultural capital featuring Mughal architecture, vibrant food streets, and rich history.',
        'full_description': 'Lahore is the cultural heart of Pakistan, a city that has been the seat of empires for centuries. From the magnificent Badshahi Mosque to the Lahore Fort, the city is a living museum of Mughal grandeur.\n\nThe city\'s food streets — particularly Gawalmandi and Fort Road — are legendary. The famous Lahori breakfast of halwa puri and the sizzling seekh kababs are experiences not to be missed.\n\nModern Lahore is equally vibrant, with world-class universities, museums, and a thriving arts scene.',
        'highlights': 'Badshahi Mosque — one of the world\'s largest mosques\nLahore Fort — UNESCO World Heritage Site\nShalimar Gardens — Mughal masterpiece of landscape design\nWazir Khan Mosque — intricate frescoed interiors\nAnarkali Bazaar — oldest surviving market in South Asia\nFood Street at Fort Road — best street food in Pakistan',
        'best_time_to_visit': 'October–March (pleasant winter weather, ideal for sightseeing)',
        'travel_tips': 'Visit Badshahi Mosque and Lahore Fort early morning to avoid crowds\nTake a tonga (horse cart) ride in the Old City\nTry Lahori breakfast at Data Darbar area\nBargain at Anarkali Bazaar for traditional crafts\nRespect dress codes at religious sites',
        'latitude': 31.5204, 'longitude': 74.3587, 'is_featured': True,
    },
    {
        'name': 'Fairy Meadows',
        'region': 'Northern Areas',
        'type': 'Natural',
        'short_description': 'A magical alpine meadow at the base of Nanga Parbat — the world\'s ninth highest mountain.',
        'full_description': 'Fairy Meadows is a plateau located at the base of Nanga Parbat, one of the most iconic and challenging peaks in the world. At an altitude of approximately 3,300 meters, the meadow offers unparalleled views of the 8,126m peak.\n\nThe journey to Fairy Meadows is itself an adventure — a narrow, unpaved jeep track followed by a 3-hour trek through pine forests. The reward is one of the most spectacular camping spots in all of Pakistan.',
        'highlights': 'Nanga Parbat base camp view\nTrek to Beyal Camp for closer glacier views\nStargazing — one of Pakistan\'s best night sky spots\nLush pine forests and alpine wildflowers\nCamping at 3,300m altitude',
        'best_time_to_visit': 'June–September (summer access window; road closed rest of year)',
        'travel_tips': 'Hire a local jeep from Raikot Bridge — don\'t attempt driving yourself\nThe trek from Tato Village takes 3 hours — take it slow\nBring warm sleeping bags — temperatures drop to 0°C at night\nAcclimatize for one day before trekking to Beyal Camp\nCarry enough cash — no ATMs nearby',
        'latitude': 35.3750, 'longitude': 74.5897, 'is_featured': True,
    },
    {
        'name': 'Mohenjo-daro',
        'region': 'Sindh',
        'type': 'Historical',
        'short_description': 'One of the world\'s earliest urban settlements — a UNESCO World Heritage Site dating back 4,500 years.',
        'full_description': 'Mohenjo-daro, meaning "Mound of the Dead Men" in Sindhi, is one of the largest settlements of the ancient Indus Valley Civilization. Built around 2500 BCE, it was one of the world\'s first great cities.\n\nThe site reveals sophisticated urban planning with grid-pattern streets, advanced drainage systems, and multi-story brick buildings. The famous Great Bath is one of the earliest public water tanks in the ancient world.',
        'highlights': 'The Great Bath — ancient public water tank\nGridded street layout — early urban planning\nThe Granary — massive civic storage building\nMuseum with Indus artifacts and seals\nDancing Girl bronze statue (replica on site)',
        'best_time_to_visit': 'November–February (cooler weather; avoid scorching Sindh summers)',
        'travel_tips': 'Hire a local guide — they bring the ruins to life\nVisit the on-site museum first for context\nWear comfortable walking shoes — uneven terrain\nBring water and sun protection\nNearest city is Larkana — book accommodation there',
        'latitude': 27.3244, 'longitude': 68.1378, 'is_featured': True,
    },
    {
        'name': 'Swat Valley',
        'region': 'Khyber Pakhtunkhwa',
        'type': 'Natural',
        'short_description': 'Called the "Switzerland of Pakistan" — lush green valleys, crystal rivers, and ancient Buddhist ruins.',
        'full_description': 'Swat Valley, often called the Switzerland of Pakistan, is one of the most beautiful valleys in the world. Located in Khyber Pakhtunkhwa, it is a land of emerald rivers, alpine meadows, and snow-capped peaks.\n\nSwat was once the heart of the ancient Gandhara Buddhist civilization. Numerous Buddhist stupas and carvings still dot the landscape, making it as historically rich as it is naturally beautiful.',
        'highlights': 'Malam Jabba Ski Resort — Pakistan\'s only ski resort\nKalam Valley — pristine alpine meadows\nBuddhist Ruins at Butkara — 2nd century BCE stupas\nUshu Forest — dense pine and deodar forests\nMahudand Lake — crystal-clear glacial lake',
        'best_time_to_visit': 'May–October for summer; December–February for snow and skiing',
        'travel_tips': 'Take the Swat Motorway from Islamabad — much faster\nStay in Mingora for central access to all attractions\nHire a local guide for Buddhist sites — they know hidden gems\nRespect local customs — conservative dress is appreciated\nBargain for Swati embroidery and handicrafts',
        'latitude': 35.2227, 'longitude': 72.4258, 'is_featured': True,
    },
    {
        'name': 'Karachi — City of Lights',
        'region': 'Sindh',
        'type': 'Cultural',
        'short_description': 'Pakistan\'s largest city with stunning beaches, diverse cuisine, and a vibrant cosmopolitan culture.',
        'full_description': 'Karachi is Pakistan\'s largest city and economic powerhouse. A melting pot of cultures, languages, and cuisines, it is a city that never sleeps. From the upscale Defense Housing Authority to the colorful Saddar bazaars, Karachi offers something for everyone.\n\nThe city\'s coastline stretches for miles, with Clifton Beach and French Beach offering stunning sunset views. The Karachi seafood scene is world-renowned.',
        'highlights': 'Clifton Beach — iconic seafront promenade\nMazar-e-Quaid — mausoleum of Pakistan\'s founder\nMohatta Palace Museum — beautiful Indo-Saracenic architecture\nNational Museum of Pakistan\nKarachi Seafood at Do Darya restaurant strip\nSaddar Bazaar — historic commercial district',
        'best_time_to_visit': 'November–February (cooler and less humid coastal weather)',
        'travel_tips': 'Use ride-hailing apps (Careem/InDrive) for safe transport\nVisit Empress Market early morning for the best experience\nKarachi traffic is notorious — plan extra time\nTry the BBQ Tonight restaurant for authentic grilled food\nFrench Beach requires private transport — hire a van',
        'latitude': 24.8607, 'longitude': 67.0011, 'is_featured': True,
    },
    {
        'name': 'Skardu',
        'region': 'Northern Areas',
        'type': 'Natural',
        'short_description': 'Gateway to K2 and world\'s highest peaks — home to Shangrila Resort, Satpara Lake, and Shigar Fort.',
        'full_description': 'Skardu is the gateway to some of the world\'s highest mountains, including K2 (8,611m), Broad Peak, and the Gasherbrums. Located at 2,228m, this high-altitude city in Gilgit-Baltistan is surrounded by dramatic desert mountains and crystal-clear rivers.',
        'highlights': 'Shangrila Resort and Upper Kachura Lake\nSatpara Lake — stunning blue reservoir\nDeosai Plains — world\'s second highest plateau\nShigar Fort (Serena Hotel)\nK2 Base Camp Trek starting point',
        'best_time_to_visit': 'June–September (roads open; ideal for trekking and sightseeing)',
        'travel_tips': 'Fly from Islamabad — save 20 hours of driving (weather-dependent)\nBook accommodation well in advance in peak season\nDeosai Plains require a 4WD vehicle\nBring NOC (No Objection Certificate) for restricted trekking zones\nCarry sufficient cash — ATMs are limited',
        'latitude': 35.2971, 'longitude': 75.6373, 'is_featured': False,
    },
    {
        'name': 'Naran & Kaghan Valley',
        'region': 'Khyber Pakhtunkhwa',
        'type': 'Natural',
        'short_description': 'Home to the turquoise Saiful Malook Lake and majestic alpine scenery loved by trekkers.',
        'full_description': 'Naran and the Kaghan Valley form one of Pakistan\'s most popular tourist destinations. The Kunhar River runs through the valley, flanked by pine forests and dramatic peaks. Saiful Malook, a glacial lake at 3,224m, is considered one of the most beautiful in the world.',
        'highlights': 'Lake Saiful Malook — legendary glacial lake\nBabusar Pass — 4,173m mountain pass with panoramic views\nLulusar Lake — picturesque high-altitude lake\nKunhar River rafting in summer\nKaghan town — base for upper valley treks',
        'best_time_to_visit': 'June–September (Babusar Pass open); avoid April–May (snowmelt floods)',
        'travel_tips': 'Travel to Saiful Malook by jeep only — no regular vehicles\nStart from Naran very early (5 AM) to beat afternoon clouds\nBabusar Pass road is narrow — drive carefully\nAltitude sickness possible at lake — rest if needed\nBook Naran hotels months ahead for July–August',
        'latitude': 34.9089, 'longitude': 73.6508, 'is_featured': False,
    },
    {
        'name': 'Taxila — Gandhara Ruins',
        'region': 'Punjab',
        'type': 'Historical',
        'short_description': 'Ancient city of the Gandhara civilization — a UNESCO site with Buddhist monasteries and ruins over 3,000 years old.',
        'full_description': 'Taxila is one of the most important archaeological sites in Asia. A UNESCO World Heritage Site, it contains the ruins of three great cities from different eras — Bhir Mound (600 BCE), Sirkap (200 BCE), and Sirsukh (1st century CE).\n\nTaxila was one of the great learning centers of the ancient world, rivaling Athens and Alexandria. Its Gandharan art — a fusion of Greek and Buddhist styles — is displayed in the excellent Taxila Museum.',
        'highlights': 'Taxila Museum — one of Pakistan\'s best museums\nDharmarajika Stupa — major Buddhist pilgrimage site\nSirkap ruins — Parthian-era city grid\nJaulian Monastery — impressive 2nd century CE complex\nMohra Muradu Monastery — beautiful stucco Buddha figures',
        'best_time_to_visit': 'October–March (pleasant weather for outdoor exploration)',
        'travel_tips': 'Start at Taxila Museum for historical context\nHire a local guide — they reveal hidden details\nBring comfortable walking shoes — large site\nTaxila is a day trip from Islamabad (~35 km)\nCombine with Margalla Hills visit for a full day',
        'latitude': 33.7465, 'longitude': 72.8362, 'is_featured': False,
    },
    {
        'name': 'Quetta & Ziarat',
        'region': 'Balochistan',
        'type': 'Natural',
        'short_description': 'Known as the "Fruit Garden of Pakistan" — famous for juniper forests, apple orchards, and cool climate.',
        'full_description': 'Quetta, the capital of Balochistan, sits in a broad valley surrounded by dramatic mountains. At 1,680m elevation, it enjoys a cooler climate than most Pakistani cities. The city is famous for its fresh fruits, especially apples, pomegranates, and grapes.\n\nZiarat, 130km from Quetta, is home to one of the world\'s largest juniper forests — some trees are over 5,000 years old. The Quaid-e-Azam Residency, where Pakistan\'s founder spent his last days, is also located here.',
        'highlights': 'Quaid-e-Azam Residency in Ziarat\nJuniper Forest — 5,000-year-old trees, world\'s second largest\nHanna Lake — beautiful artificial lake near Quetta\nSpinKarez — famous pomegranate orchards\nBolan Pass — historic mountain gateway',
        'best_time_to_visit': 'April–June and September–October (pleasant temperatures)',
        'travel_tips': 'Register with local police on arrival for safety\nHire a local driver — roads can be confusing\nZiarat is a 2-hour drive from Quetta on a mountain road\nTry Quetta\'s famous Sajji (whole roasted lamb)\nBring extra layers — evenings get cold even in summer',
        'latitude': 30.1798, 'longitude': 67.0011, 'is_featured': False,
    },
    {
        'name': 'Islamabad & Margalla Hills',
        'region': 'Punjab',
        'type': 'Cultural',
        'short_description': 'Pakistan\'s modern capital with Faisal Mosque, Daman-e-Koh viewpoint, and the lush Margalla Hills.',
        'full_description': 'Islamabad is one of the most planned and green capital cities in the world. Built in the 1960s as a purpose-built capital, it combines modern architecture with natural beauty. The Margalla Hills National Park, right on the city\'s doorstep, offers hiking trails with views over the entire capital.\n\nFaisal Mosque, set against the dramatic backdrop of the Margalla Hills, is one of the largest mosques in the world and an architectural masterpiece.',
        'highlights': 'Faisal Mosque — one of the world\'s largest mosques\nDaman-e-Koh — panoramic viewpoint over Islamabad\nLok Virsa Museum — Pakistani folk heritage\nF-6 Supermarket food street\nMargalla Hills hiking trails (Trail 3, Trail 5)',
        'best_time_to_visit': 'October–April (spring and mild winters are most pleasant)',
        'travel_tips': 'Rent a bike or use ride-hailing apps to explore\nHike Trail 3 to Pir Sohawa for the best city views\nVisit Faisal Mosque at Fajr (dawn) for a serene experience\nF-6 food street is best visited after 8 PM\nIslamabad is the transit hub for Northern Pakistan trips',
        'latitude': 33.7294, 'longitude': 73.0931, 'is_featured': False,
    },
    {
        'name': 'Badshahi Mosque',
        'region': 'Punjab',
        'type': 'Historical',
        'short_description': 'One of the world\'s largest mosques — a Mughal masterpiece built in 1673 by Emperor Aurangzeb.',
        'full_description': 'The Badshahi Mosque in Lahore is one of the most iconic landmarks of Pakistan and the Mughal Empire. Built in 1673 by Emperor Aurangzeb, it was the world\'s largest mosque for 313 years. The mosque\'s red sandstone facade, white marble domes, and four towering minarets create a breathtaking architectural spectacle.\n\nThe mosque\'s courtyard can accommodate over 100,000 worshippers. Adjacent to the mosque is the Hazuri Bagh garden and the Samadhi of Ranjit Singh.',
        'highlights': 'Red sandstone facade with intricate marble inlay\nMain courtyard capacity: 100,000 worshippers\nMuseum inside with Islamic relics and artefacts\nAdjacent Hazuri Bagh Baradari pavilion\nNight view — illuminated against the Lahore skyline',
        'best_time_to_visit': 'October–March (cool weather for outdoor exploration in Lahore)',
        'travel_tips': 'Remove shoes before entering — shoe storage is provided\nModest dress required — avoid shorts and sleeveless tops\nBest photos from the rooftop of Lahore Fort opposite\nFriday prayers draw large crowds — arrive early\nCombine with Lahore Fort and Wazir Khan Mosque for a full day',
        'latitude': 31.5882, 'longitude': 74.3108, 'is_featured': False,
    },
]

# Ensure media/destinations/ directory exists
media_dest_dir = os.path.join(django_settings.MEDIA_ROOT, 'destinations')
os.makedirs(media_dest_dir, exist_ok=True)

# Source images directory
static_images_dir = os.path.join(django_settings.BASE_DIR, 'static', 'images')

created = 0
for d in destinations_data:
    region = regions[d['region']]
    dtype  = types[d['type']]
    obj, made = Destination.objects.get_or_create(
        name=d['name'],
        defaults={
            'region':             region,
            'destination_type':   dtype,
            'short_description':  d['short_description'],
            'full_description':   d['full_description'],
            'highlights':         d['highlights'],
            'best_time_to_visit': d['best_time_to_visit'],
            'travel_tips':        d['travel_tips'],
            'latitude':           d['latitude'],
            'longitude':          d['longitude'],
            'is_featured':        d['is_featured'],
        }
    )
    if made:
        created += 1

    # Copy image to media and associate if not already set
    img_filename = IMAGE_MAP.get(d['name'])
    if img_filename and not obj.image:
        src = os.path.join(static_images_dir, img_filename)
        dst = os.path.join(media_dest_dir, img_filename)
        if os.path.exists(src):
            shutil.copy2(src, dst)
            obj.image = f'destinations/{img_filename}'
            obj.save(update_fields=['image'])
            print(f'  Image set: {d["name"]} → {img_filename}')

print(f'Destinations created: {created} | Total: {Destination.objects.count()}')
print('Seed complete!')
