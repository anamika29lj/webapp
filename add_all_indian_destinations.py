import sqlite3
import os

# Connect to database
DB_PATH = os.path.join(os.path.dirname(__file__), "database", "travel.db")
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Additional destinations for all Indian states
additional_destinations = [
    # Andhra Pradesh
    ("Visakhapatnam", "Andhra Pradesh", "beach", "Best season: Oct-Mar", 2500, "Beautiful coastal city with beaches and hill stations", "Rushikonda Beach, Kailasagiri", 4.5),
    ("Vijayawada", "Andhra Pradesh", "culture", "Best season: Oct-Mar", 2000, "Cultural hub with temples and museums", "Kanaka Durga Temple", 4.2),
    ("Tiruchanur", "Andhra Pradesh", "religious", "Best season: Oct-Mar", 1500, "Famous for Tirupathi Temple", "Tirumala Temple", 4.8),
    
    # Arunachal Pradesh
    ("Ziro", "Arunachal Pradesh", "mountain", "Best season: Mar-Oct", 3000, "Beautiful valley with tribal culture", "Ziro Valley", 4.4),
    ("Bomdila", "Arunachal Pradesh", "mountain", "Best season: Mar-Oct", 2800, "Buddhist monasteries and mountains", "Bomdila Monastery", 4.3),
    
    # Assam
    ("Guwahati", "Assam", "culture", "Best season: Oct-Apr", 3500, "Gateway to Northeast with temples", "Kamakhya Temple", 4.3),
    ("Kaziranga", "Assam", "wildlife", "Best season: Nov-Apr", 5000, "Famous for one-horned rhinoceros", "Kaziranga National Park", 4.7),
    ("Majuli", "Assam", "culture", "Best season: Oct-Mar", 2500, "Largest river island with Vaishnavite culture", "Majuli Island", 4.5),
    
    # Bihar
    ("Patna", "Bihar", "culture", "Best season: Oct-Mar", 2500, "Ancient city with rich history", "Gol Ghar, Patna Museum", 4.1),
    ("Gaya", "Bihar", "religious", "Best season: Oct-Mar", 2000, "Religious hub with Buddhist temples", "Mahabodhi Temple", 4.5),
    ("Rajgir", "Bihar", "religious", "Best season: Oct-Mar", 2200, "Ancient Buddhist pilgrimage site", "Vulture Peak, Hot Springs", 4.4),
    
    # Chhattisgarh
    ("Raipur", "Chhattisgarh", "culture", "Best season: Oct-Mar", 2000, "Gateway to tribal destinations", "Mahant Ghasidas Museum", 4.0),
    ("Bilaspurisgarh", "", "Chhattculture", "Best season: Oct-Mar", 1800, "Famous for Ratanpur wildlife", "Kanan Pendari Zoo", 3.9),
    ("Jagdalpur", "Chhattisgarh", "adventure", "Best season: Oct-Mar", 2500, "Tribal culture and waterfalls", "Chitrakoot Falls", 4.3),
    
    # Goa (already has 3, add more)
    ("Dudhsagar", "Goa", "waterfall", "Best season: Oct-May", 1500, "Famous four-tiered waterfall", "Dudhsagar Falls", 4.6),
    
    # Gujarat (already has 2)
    ("Surat", "Gujarat", "culture", "Best season: Oct-Mar", 3000, "Diamond city with beaches", " Dumas Beach", 4.1),
    ("Vadodara", "Gujarat", "culture", "Best season: Oct-Mar", 2800, "Cultural capital with palaces", "Laxmi Vilas Palace", 4.3),
    ("Dwarka", "Gujarat", "religious", "Best season: Oct-Mar", 2500, "Holy city of Lord Krishna", "Dwarkadhish Temple", 4.7),
    ("Somnath", "Gujarat", "religious", "Best season: Oct-Mar", 2200, "Famous Shiva temple", "Somnath Temple", 4.6),
    ("Patan", "Gujarat", "culture", "Best season: Oct-Mar", 1800, "Historic city with stepwells", "Rani ki Vav", 4.4),
    
    # Haryana
    ("Gurgaon", "Haryana", "culture", "Best season: Oct-Mar", 3500, "Modern city with malls", "Kingdom of Dreams", 4.0),
    ("Karnal", "Haryana", "culture", "Best season: Oct-Mar", 2000, "Green city with gardens", "Karna Lake", 3.9),
    
    # Himachal Pradesh (already has 5)
    ("Kullu", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 3500, "Valley of gods", "Kullu Manali", 4.5),
    ("Chail", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 2800, "Hill station with palace", "Chail Palace", 4.3),
    ("Dalhousie", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 3200, "British hill station", "Khajjiar", 4.4),
    
    # Jharkhand
    ("Ranchi", "Jharkhand", "culture", "Best season: Oct-Mar", 2500, "Capital city with waterfalls", "Hundru Falls", 4.0),
    ("Jamshedpur", "Jharkhand", "culture", "Best season: Oct-Mar", 2800, "Steel city with parks", " Jubilee Park", 4.1),
    ("Bokaro", "Jharkhand", "culture", "Best season: Oct-Mar", 2000, "Steel city with zoo", "Bokaro Steel City", 3.8),
    
    # Karnataka (already has 3)
    ("Mangalore", "Karnataka", "beach", "Best season: Oct-Mar", 3500, "Coastal city with beaches", "Panambur Beach", 4.2),
    ("Chikmagalur", "Karnataka", "mountain", "Best season: Oct-May", 3000, "Coffee plantations", "Mullayanagiri", 4.5),
    ("Coorg", "Karnataka", "mountain", "Best season: Oct-May", 4000, "Scotland of India", "Dubare Elephant Camp", 4.7),
    ("Hampi", "Karnataka", "culture", "Best season: Oct-Feb", 2500, "UNESCO World Heritage Site", "Virupaksha Temple", 4.8),
    ("Mysore", "Karnataka", "culture", "Best season: Oct-Mar", 3500, "Palace city", "Mysore Palace", 4.6),
    
    # Kerala (already has 3)
    ("Wayanad", "Kerala", "mountain", "Best season: Oct-May", 3500, "Green mountains", "Chembra Peak", 4.5),
    ("Kovalam", "Kerala", "beach", "Best season: Oct-Mar", 4000, "Famous beach destination", "Lighthouse Beach", 4.4),
    ("Thekkady", "Kerala", "wildlife", "Best season: Oct-May", 4500, "Wildlife sanctuary", "Periyar Tiger Reserve", 4.6),
    
    # Madhya Pradesh (already has 4)
    ("Bhopal", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 3000, "City of Lakes", "Upper Lake", 4.2),
    ("Jabalpur", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 2500, "Marble city with gorge", "Madan Mahal", 4.1),
    ("Sanchi", "Madhya Pradesh", "religious", "Best season: Oct-Mar", 2000, "Buddhist stupa", "Great Stupa", 4.5),
    
    # Maharashtra (already has 3)
    ("Pune", "Maharashtra", "culture", "Best season: Oct-Mar", 3500, "Cultural capital", "Shaniwar Wada", 4.3),
    ("Nagpur", "Maharashtra", "culture", "Best season: Oct-Mar", 2800, "Orange city", "Sitabuldi Fort", 4.0),
    ("Mahabaleshwar", "Maharashtra", "mountain", "Best season: Mar-Jun", 4000, "Hill station with valleys", "Pratapgad Fort", 4.5),
    ("Shirdi", "Maharashtra", "religious", "Best season: Oct-Mar", 2000, "Sai Baba temple", "Sai Baba Temple", 4.7),
    ("Ajanta Ellora", "Maharashtra", "culture", "Best season: Oct-Mar", 3000, "Cave temples", "Ajanta Caves", 4.8),
    
    # Manipur
    ("Imphal", "Manipur", "culture", "Best season: Oct-Mar", 2800, "Cultural heritage", "Kangla Fort", 4.2),
    ("Loktak", "Manipur", "lake", "Best season: Oct-Mar", 2500, "Floating lake", "Keibul Lamjao", 4.4),
    
    # Meghalaya (already has 1)
    ("Cherrapunji", "Meghalaya", "nature", "Best season: Oct-Mar", 3000, "Wettest place on earth", "Nohsngithiang Falls", 4.5),
    ("Tura", "Meghalaya", "mountain", "Best season: Oct-Mar", 2500, "Western highlands", "Tura Peak", 4.2),
    
    # Mizoram
    ("Aizawl", "Mizoram", "culture", "Best season: Oct-Mar", 2800, "Capital city", "Solomon's Temple", 4.1),
    ("Lunglei", "Mizoram", "culture", "Best season: Oct-Mar", 2500, "Southern Mizoram", "Khawnglung", 4.0),
    
    # Nagaland
    ("Kohima", "Nagaland", "culture", "Best season: Oct-Mar", 3000, "Capital with war cemetery", "Kohima War Cemetery", 4.3),
    ("Dimapur", "Nagaland", "culture", "Best season: Oct-Mar", 2500, "Gateway to Nagaland", "Kachari Ruins", 4.0),
    
    # Odisha (already has 2)
    ("Konark", "Odisha", "culture", "Best season: Oct-Feb", 2500, "Sun temple", "Konark Sun Temple", 4.7),
    ("Cuttack", "Odisha", "culture", "Best season: Oct-Mar", 2000, "Historic city", "Barabati Fort", 4.1),
    ("Sambalpur", "Odisha", "culture", "Best season: Oct-Mar", 1800, "Cultural hub", "Hirakud Dam", 4.0),
    
    # Punjab (already has 1)
    ("Chandigarh", "Punjab", "culture", "Best season: Oct-Mar", 4000, "Beautiful planned city", "Rock Garden", 4.4),
    ("Ludhiana", "Punjab", "culture", "Best season: Oct-Mar", 3000, "Industrial city", "Gurudwara", 3.9),
    ("Jalandhar", "Punjab", "culture", "Best season: Oct-Mar", 2500, "Sports city", "Devi Talab", 4.0),
    ("Amritsar", "Punjab", "religious", "Best season: Oct-Mar", 3000, "Golden Temple city", "Golden Temple", 4.9),
    
    # Rajasthan (already has 4)
    ("Bikaner", "Rajasthan", "culture", "Best season: Oct-Mar", 2800, "Camel city", "Junagarh Fort", 4.3),
    ("Ajmer", "Rajasthan", "religious", "Best season: Oct-Mar", 2500, "Sufi shrine", "Ajmer Sharif", 4.5),
    ("Mount Abu", "Rajasthan", "mountain", "Best season: Apr-Jun", 3500, "Hill station in desert", "Dilwara Temples", 4.4),
    ("Chittorgarh", "Rajasthan", "culture", "Best season: Oct-Mar", 2500, "Fort city", "Chittorgarh Fort", 4.4),
    
    # Sikkim (already has 1)
    ("Pelling", "Sikkim", "mountain", "Best season: Mar-Jun", 3500, "Near Khangchendzonga", "Pemayangtse Monastery", 4.5),
    ("Namchi", "Sikkim", "religious", "Best season: Mar-Jun", 3000, "Buddist pilgrimage", "Samdruptse", 4.4),
    
    # Tamil Nadu (already has 4)
    ("Kodaikanal", "Tamil Nadu", "mountain", "Best season: Apr-Jun", 3500, "Princess of hill stations", "Kodaikanal Lake", 4.5),
    ("Yercaud", "Tamil Nadu", "mountain", "Best season: Apr-Jun", 2500, "Salem hill station", "Yercaud Lake", 4.2),
    ("Kanyakumari", "Tamil Nadu", "beach", "Best season: Oct-Mar", 3500, "Tip of India", "Vivekananda Rock", 4.7),
    ("Chennai", "Tamil Nadu", "beach", "Best season: Oct-Mar", 4500, "Capital city with beaches", "Marina Beach", 4.2),
    ("Coimbatore", "Tamil Nadu", "culture", "Best season: Oct-Mar", 3000, "Manchester of South", "Velliangiri", 4.1),
    
    # Telangana (already has 1)
    ("Warangal", "Telangana", "culture", "Best season: Oct-Mar", 2200, "Ancient city with temples", "Warangal Fort", 4.3),
    ("Karimnagar", "Telangana", "culture", "Best season: Oct-Mar", 2000, "Historic city", "Kondagattu", 4.0),
    
    # Tripura
    ("Agartala", "Tripura", "culture", "Best season: Oct-Mar", 2800, "Capital with palaces", "Ujjayanta Palace", 4.2),
    ("Unakoti", "Tripura", "religious", "Best season: Oct-Mar", 2500, "Rock cut temples", "Unakoti", 4.3),
    
    # Uttar Pradesh (already has 2)
    ("Lucknow", "Uttar Pradesh", "culture", "Best season: Oct-Mar", 3500, "City of Nawabs", "Bara Imambara", 4.4),
    ("Allahabad", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 2800, "Triveni Sangam", "Allahabad Fort", 4.5),
    ("Varanasi", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 3000, "Spiritual capital", "Kashi Vishwanath", 4.8),
    ("Mathura", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 2500, "Birthplace of Krishna", "Dwarkadhish Temple", 4.6),
    ("Agra", "Uttar Pradesh", "culture", "Best season: Oct-Mar", 3500, "City of Taj", "Taj Mahal", 4.9),
    
    # Uttarakhand (already has 4)
    ("Mussoorie", "Uttarakhand", "mountain", "Best season: Apr-Jun", 4000, "Queen of hills", "Kempty Falls", 4.5),
    ("Dehradun", "Uttarakhand", "culture", "Best season: Oct-Mar", 3500, "Capital city", "Robber's Cave", 4.3),
    ("Haridwar", "Uttarakhand", "religious", "Best season: Oct-Mar", 2800, "Ganga aarti", "Har Ki Pauri", 4.6),
    
    # West Bengal (already has 1)
    ("Kolkata", "West Bengal", "culture", "Best season: Oct-Mar", 4000, "Cultural capital", "Victoria Memorial", 4.3),
    ("Durgapur", "West Bengal", "culture", "Best season: Oct-Mar", 2800, "Steel city", "Durgapur Steel Plant", 4.0),
    ("Murshidabad", "West Bengal", "culture", "Best season: Oct-Mar", 2200, "Historic city", "Hazarduari Palace", 4.2),
    ("Sundarbans", "West Bengal", "wildlife", "Best season: Sep-Mar", 5000, "Royal Bengal tigers", "Sundarbans National Park", 4.6),
]

# Insert additional destinations
for dest in additional_destinations:
    try:
        cur.execute("""
            INSERT INTO destinations (name, state, category, best_season, cost_per_day, description, attractions, rating)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, dest + (4.0,))  # Default rating
        print(f"Added: {dest[0]} - {dest[1]}")
    except sqlite3.IntegrityError:
        print(f"Already exists: {dest[0]} - {dest[1]}")

conn.commit()

# Count total destinations
cur.execute("SELECT COUNT(*) FROM destinations")
total = cur.fetchone()[0]
print(f"\nTotal destinations now: {total}")

conn.close()

