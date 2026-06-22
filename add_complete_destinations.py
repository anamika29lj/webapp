import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "database", "travel.db")
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Complete list of all popular Indian destinations from every state
all_destinations = [
    # ANDAMAN & NICOBAR
    ("Port Blair", "Andaman & Nicobar", "beach", "Best season: Oct-May", 3500, "Capital with Cellular Jail", "Cellular Jail, Ross Island", 4.5),
    ("Havelock Island", "Andaman & Nicobar", "beach", "Best season: Oct-May", 4500, "Famous Radhanagar Beach", "Radhanagar Beach", 4.8),
    ("Neil Island", "Andaman & Nicobar", "beach", "Best season: Oct-May", 3800, "Lush green island", "Bharatpur Beach", 4.4),
    
    # ANDHRA PRADESH
    ("Tirupati", "Andhra Pradesh", "religious", "Best season: Oct-Mar", 2000, "Famous Tirumala Temple", "Tirumala Temple", 4.9),
    ("Visakhapatnam", "Andhra Pradesh", "beach", "Best season: Oct-Mar", 3000, "City of Destiny", "Rushikonda Beach", 4.5),
    ("Vijayawada", "Andhra Pradesh", "culture", "Best season: Oct-Mar", 2500, "Krishna River city", "Kanaka Durga Temple", 4.3),
    ("Amaravati", "Andhra Pradesh", "culture", "Best season: Oct-Mar", 2200, "Ancient Buddhist site", "Amaravati Stupa", 4.2),
    ("Srikalahasti", "Andhra Pradesh", "religious", "Best season: Oct-Mar", 1800, "Famous Shiva temple", "Srikalahasti Temple", 4.6),
    ("Kakinada", "Andhra Pradesh", "beach", "Best season: Oct-Mar", 2500, "Coastal city", "Uppada Beach", 4.1),
    
    # ARUNACHAL PRADESH
    ("Tawang", "Arunachal Pradesh", "mountain", "Best season: Mar-Oct", 4000, "Buddhist monastery", "Tawang Monastery", 4.8),
    ("Ziro", "Arunachal Pradesh", "mountain", "Best season: Mar-Oct", 3200, "Apatani valley", "Ziro Valley", 4.5),
    ("Bomdila", "Arunachal Pradesh", "mountain", "Best season: Mar-Oct", 3000, "Buddhist heritage", "Bomdila Monastery", 4.4),
    ("Itanagar", "Arunachal Pradesh", "culture", "Best season: Mar-Oct", 2800, "Capital city", "Ganga Lake", 4.2),
    ("Namdapha", "Arunachal Pradesh", "wildlife", "Best season: Nov-Apr", 3500, "Biodiversity hotspot", "Namdapha National Park", 4.3),
    
    # ASSAM
    ("Guwahati", "Assam", "culture", "Best season: Oct-Apr", 3500, "Gateway to Northeast", "Kamakhya Temple", 4.4),
    ("Kaziranga", "Assam", "wildlife", "Best season: Nov-Apr", 5000, "One-horned rhinoceros", "Kaziranga National Park", 4.9),
    ("Majuli", "Assam", "culture", "Best season: Oct-Mar", 2800, "Largest river island", "Majuli Island", 4.6),
    ("Sivasagar", "Assam", "culture", "Best season: Oct-Mar", 2200, "Ahom heritage", "Sivasagar Tanks", 4.3),
    ("Dibrugarh", "Assam", "culture", "Best season: Oct-Mar", 2500, "Tea city", "Dibrugarh", 4.1),
    
    # BIHAR
    ("Patna", "Bihar", "culture", "Best season: Oct-Mar", 2800, "Ancient city", "Gol Ghar", 4.2),
    ("Gaya", "Bihar", "religious", "Best season: Oct-Mar", 2200, "Buddhist pilgrimage", "Mahabodhi Temple", 4.7),
    ("Rajgir", "Bihar", "religious", "Best season: Oct-Mar", 2500, "Ancient Buddhist site", "Vulture Peak", 4.6),
    ("Nalanda", "Bihar", "culture", "Best season: Oct-Mar", 2000, "Ancient university", "Nalanda University", 4.5),
    ("Bodh Gaya", "Bihar", "religious", "Best season: Oct-Mar", 2500, "Buddha's enlightenment", "Mahabodhi Temple", 4.9),
    
    # CHHATTISGARH
    ("Raipur", "Chhattisgarh", "culture", "Best season: Oct-Mar", 2500, "Capital city", "Mahant Ghasidas Museum", 4.0),
    ("Bilaspur", "Chhattisgarh", "culture", "Best season: Oct-Mar", 2000, "City of mines", "Kanan Pendari", 3.9),
    ("Jagdalpur", "Chhattisgarh", "adventure", "Best season: Oct-Mar", 2800, "Tribal culture", "Chitrakoot Falls", 4.4),
    ("Durg", "Chhattisgarh", "culture", "Best season: Oct-Mar", 2200, "Steel city", "Durg", 3.8),
    ("Bastar", "Chhattisgarh", "culture", "Best season: Oct-Mar", 2500, "Tribal region", "Bastar Palace", 4.2),
    
    # GOA
    ("North Goa", "Goa", "beach", "Best season: Oct-Mar", 4500, "Party hub", "Baga Beach", 4.6),
    ("South Goa", "Goa", "beach", "Best season: Oct-Mar", 5000, "Luxury beaches", "Palolem Beach", 4.7),
    ("Panjim", "Goa", "culture", "Best season: Oct-Mar", 3500, "Capital city", "Dona Paula", 4.4),
    ("Margao", "Goa", "culture", "Best season: Oct-Mar", 3000, "South Goa hub", "Colva Beach", 4.3),
    ("Vasco da Gama", "Goa", "culture", "Best season: Oct-Mar", 2800, "Port city", "Benaulim Beach", 4.2),
    ("Dudhsagar", "Goa", "waterfall", "Best season: Oct-May", 2000, "Famous waterfall", "Dudhsagar Falls", 4.7),
    
    # GUJARAT
    ("Ahmedabad", "Gujarat", "culture", "Best season: Oct-Mar", 3500, "Textile city", "Sabarmati Ashram", 4.4),
    ("Surat", "Gujarat", "beach", "Best season: Oct-Mar", 3200, "Diamond city", "Dumas Beach", 4.2),
    ("Vadodara", "Gujarat", "culture", "Best season: Oct-Mar", 3000, "Cultural capital", "Laxmi Vilas Palace", 4.5),
    ("Dwarka", "Gujarat", "religious", "Best season: Oct-Mar", 2800, "Krishna's city", "Dwarkadhish Temple", 4.8),
    ("Somnath", "Gujarat", "religious", "Best season: Oct-Mar", 2500, "Shiva temple", "Somnath Temple", 4.7),
    ("Rann of Kutch", "Gujarat", "nature", "Best season: Nov-Feb", 3000, "Salt desert", "Rann Utsav", 4.6),
    ("Patan", "Gujarat", "culture", "Best season: Oct-Mar", 2200, "Stepwell city", "Rani ki Vav", 4.5),
    ("Junagadh", "Gujarat", "culture", "Best season: Oct-Mar", 2500, "Gir forest", "Junagadh Fort", 4.3),
    
    # HARYANA
    ("Gurgaon", "Haryana", "culture", "Best season: Oct-Mar", 4000, "IT hub", "Kingdom of Dreams", 4.1),
    ("Karnal", "Haryana", "nature", "Best season: Oct-Mar", 2200, "Green city", "Karna Lake", 4.0),
    ("Kurukshetra", "Haryana", "religious", "Best season: Oct-Mar", 2000, "Battlefield of Mahabharata", "Brahm Sarovar", 4.4),
    ("Faridabad", "Haryana", "culture", "Best season: Oct-Mar", 2500, "Industrial city", "Surajkund", 3.9),
    ("Rohtak", "Haryana", "culture", "Best season: Oct-Mar", 2000, "Heritage city", "Rohtak", 3.7),
    
    # HIMACHAL PRADESH
    ("Shimla", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 4500, "Queen of Hills", "Mall Road", 4.7),
    ("Manali", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 5000, "Valley of Gods", "Hadimba Temple", 4.8),
    ("Dharamshala", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 4000, "Dalai Lama home", "McLeodganj", 4.6),
    ("Kullu", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 3800, "Kullu Valley", "Raghunath Temple", 4.5),
    ("Kasol", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 3500, "Mini Israel", "Parvati Valley", 4.4),
    ("Dalhousie", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 4000, "British hill station", "Khajjiar", 4.5),
    ("Chail", "Himachal Pradesh", "mountain", "Best season: Apr-Jun", 3200, "Peaceful hill", "Chail Palace", 4.3),
    ("Spiti Valley", "Himachal Pradesh", "mountain", "Best season: May-Oct", 4500, "Cold desert", "Key Monastery", 4.8),
    
    # JAMMU & KASHMIR
    ("Srinagar", "Jammu & Kashmir", "mountain", "Best season: Apr-Oct", 5000, "Summer capital", "Dal Lake", 4.8),
    ("Leh", "Ladakh", "mountain", "Best season: May-Sep", 5500, "High altitude desert", "Pangong Lake", 4.9),
    ("Gulmarg", "Jammu & Kashmir", "mountain", "Best season: Dec-Mar", 4500, "Skiing destination", "Gulmarg Gondola", 4.7),
    ("Pahalgam", "Jammu & Kashmir", "mountain", "Best season: Apr-Oct", 4000, "Valley of Shepherds", "Betaab Valley", 4.6),
    ("Jammu", "Jammu & Kashmir", "religious", "Best season: Oct-Mar", 3000, "City of Temples", "Vaishno Devi", 4.5),
    ("Nubra Valley", "Ladakh", "mountain", "Best season: May-Sep", 5000, "Valley of Flowers", "Diskit Monastery", 4.7),
    ("Kargil", "Ladakh", "culture", "Best season: May-Sep", 4000, "War hero city", "Kargil War Memorial", 4.4),
    
    # JHARKHAND
    ("Ranchi", "Jharkhand", "culture", "Best season: Oct-Mar", 2800, "Capital city", "Hundru Falls", 4.1),
    ("Jamshedpur", "Jharkhand", "culture", "Best season: Oct-Mar", 3000, "Steel city", "Jubilee Park", 4.2),
    ("Bokaro", "Jharkhand", "culture", "Best season: Oct-Mar", 2200, "Steel city", "Bokaro Steel City", 4.0),
    ("Dhanbad", "Jharkhand", "culture", "Best season: Oct-Mar", 2500, "Coal capital", "Parasnath", 3.9),
    ("Deoghar", "Jharkhand", "religious", "Best season: Oct-Mar", 2200, "Shiva temple", "Baidyanath Temple", 4.5),
    
    # KARNATAKA
    ("Bangalore", "Karnataka", "culture", "Best season: Oct-May", 5000, "Silicon Valley", "Bangalore Palace", 4.4),
    ("Mysore", "Karnataka", "culture", "Best season: Oct-Mar", 3500, "Palace city", "Mysore Palace", 4.8),
    ("Coorg", "Karnataka", "mountain", "Best season: Oct-May", 4500, "Scotland of India", "Dubare Elephant Camp", 4.8),
    ("Hampi", "Karnataka", "culture", "Best season: Oct-Feb", 2800, "UNESCO World Heritage", "Virupaksha Temple", 4.9),
    ("Mangalore", "Karnataka", "beach", "Best season: Oct-Mar", 3500, "Coastal city", "Panambur Beach", 4.3),
    ("Chikmagalur", "Karnataka", "mountain", "Best season: Oct-May", 3500, "Coffee plantations", "Mullayanagiri", 4.6),
    ("Udupi", "Karnataka", "religious", "Best season: Oct-Mar", 2500, "Temple city", "Krishna Temple", 4.5),
    ("Gokarna", "Karnataka", "beach", "Best season: Oct-Mar", 3000, "Beach pilgrimage", "Om Beach", 4.5),
    ("Badami", "Karnataka", "culture", "Best season: Oct-Mar", 2500, "Cave temples", "Badami Caves", 4.6),
    ("Halebid", "Karnataka", "culture", "Best season: Oct-Mar", 2200, "Hoysala temples", "Hoysaleswara Temple", 4.5),
    
    # KERALA
    ("Kochi", "Kerala", "beach", "Best season: Oct-Mar", 4000, "Queen of Arabian Sea", "Fort Kochi", 4.5),
    ("Munnar", "Kerala", "mountain", "Best season: Oct-May", 4500, "Tea gardens", "Tea Gardens", 4.8),
    ("Alleppey", "Kerala", "lake", "Best season: Oct-Mar", 4000, "Venice of East", "Alleppey Backwaters", 4.8),
    ("Kovalam", "Kerala", "beach", "Best season: Oct-Mar", 4500, "Beach destination", "Lighthouse Beach", 4.6),
    ("Wayanad", "Kerala", "mountain", "Best season: Oct-May", 3800, "Green mountains", "Chembra Peak", 4.7),
    ("Thekkady", "Kerala", "wildlife", "Best season: Oct-May", 4500, "Wildlife sanctuary", "Periyar Tiger Reserve", 4.7),
    ("Kumarakom", "Kerala", "lake", "Best season: Oct-Mar", 4000, "Backwater destination", "Vembanad Lake", 4.5),
    ("Thrissur", "Kerala", "culture", "Best season: Oct-Mar", 3000, "Cultural capital", "Vadakkunnathan Temple", 4.5),
    ("Kannur", "Kerala", "beach", "Best season: Oct-Mar", 2800, "Northern Kerala", "St. Angelo Fort", 4.3),
    ("Kollam", "Kerala", "lake", "Best season: Oct-Mar", 3000, "Port city", "Ashtamudi Lake", 4.2),
    
    # MADHYA PRADESH
    ("Bhopal", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 3500, "City of Lakes", "Upper Lake", 4.3),
    ("Indore", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 3200, "Commercial capital", "Rajwada", 4.3),
    ("Ujjain", "Madhya Pradesh", "religious", "Best season: Oct-Mar", 2500, "City of Temples", "Mahakaleshwar", 4.7),
    ("Khajuraho", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 3000, "Temple sculptures", "Khajuraho Temples", 4.8),
    ("Gwalior", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 2800, "Fort city", "Gwalior Fort", 4.5),
    ("Jabalpur", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 2500, "Marble city", "Madan Mahal", 4.3),
    ("Orchha", "Madhya Pradesh", "culture", "Best season: Oct-Mar", 2200, "Historic town", "Orchha Fort", 4.4),
    ("Pachmarhi", "Madhya Pradesh", "mountain", "Best season: Oct-Jun", 3000, "Hill station", "Bee Falls", 4.4),
    
    # MAHARASHTRA
    ("Mumbai", "Maharashtra", "beach", "Best season: Oct-May", 6000, "City of Dreams", "Gateway of India", 4.5),
    ("Pune", "Maharashtra", "culture", "Best season: Oct-Mar", 4000, "Cultural capital", "Shaniwar Wada", 4.4),
    ("Nagpur", "Maharashtra", "culture", "Best season: Oct-Mar", 3000, "Orange city", "Sitabuldi Fort", 4.1),
    ("Aurangabad", "Maharashtra", "culture", "Best season: Oct-Mar", 3500, "Cave city", "Ellora Caves", 4.8),
    ("Mahabaleshwar", "Maharashtra", "mountain", "Best season: Mar-Jun", 4500, "Hill station", "Pratapgad Fort", 4.6),
    ("Lonavala", "Maharashtra", "mountain", "Best season: Jun-Feb", 3500, "Hill station", "Tiger's Leap", 4.4),
    ("Shirdi", "Maharashtra", "religious", "Best season: Oct-Mar", 2500, "Sai Baba temple", "Sai Baba Temple", 4.8),
    ("Nashik", "Maharashtra", "religious", "Best season: Oct-Mar", 3000, "Wine capital", "Trimbakeshwar", 4.4),
    ("Kolhapur", "Maharashtra", "culture", "Best season: Oct-Mar", 2800, "Temple city", "Mahalakshmi Temple", 4.3),
    ("Ahmednagar", "Maharashtra", "culture", "Best season: Oct-Mar", 2500, "Fort city", "Ahmednagar Fort", 4.1),
    
    # MANIPUR
    ("Imphal", "Manipur", "culture", "Best season: Oct-Mar", 3000, "Capital city", "Kangla Fort", 4.3),
    ("Loktak", "Manipur", "lake", "Best season: Oct-Mar", 2800, "Floating lake", "Keibul Lamjao", 4.5),
    ("Ukhrul", "Manipur", "mountain", "Best season: Oct-Mar", 2500, "Land of flowers", "Shirui", 4.2),
    
    # MEGHALAYA
    ("Shillong", "Meghalaya", "mountain", "Best season: Oct-Jun", 4000, "Scotland of East", "Elephant Falls", 4.6),
    ("Cherrapunji", "Meghalaya", "nature", "Best season: Oct-Mar", 3500, "Wettest place", "Nohsngithiang Falls", 4.7),
    ("Tura", "Meghalaya", "mountain", "Best season: Oct-Mar", 2800, "Western peaks", "Tura Peak", 4.3),
    ("Mawlynnong", "Meghalaya", "nature", "Best season: Oct-Mar", 2500, "Cleanest village", "Living Root Bridge", 4.5),
    
    # MIZORAM
    ("Aizawl", "Mizoram", "culture", "Best season: Oct-Mar", 3000, "Capital city", "Solomon's Temple", 4.2),
    ("Lunglei", "Mizoram", "culture", "Best season: Oct-Mar", 2800, "Southern Mizoram", "Khawnglung", 4.1),
    ("Champhai", "Mizoram", "mountain", "Best season: Oct-Mar", 2700, "Border town", "Murlen National Park", 4.0),
    
    # NAGALAND
    ("Kohima", "Nagaland", "culture", "Best season: Oct-Mar", 3200, "Capital city", "Kohima War Cemetery", 4.4),
    ("Dimapur", "Nagaland", "culture", "Best season: Oct-Mar", 2800, "Gateway to Nagaland", "Kachari Ruins", 4.1),
    ("Mokokchung", "Nagaland", "culture", "Best season: Oct-Mar", 2600, "Cultural hub", "Mokokchung", 4.2),
    
    # ODISHA
    ("Bhubaneswar", "Odisha", "religious", "Best season: Oct-Feb", 3500, "Temple city", "Lingaraj Temple", 4.6),
    ("Puri", "Odisha", "religious", "Best season: Oct-Feb", 3000, "Jagannath temple", "Jagannath Temple", 4.8),
    ("Konark", "Odisha", "culture", "Best season: Oct-Feb", 2800, "Sun temple", "Konark Sun Temple", 4.8),
    ("Cuttack", "Odisha", "culture", "Best season: Oct-Mar", 2500, "Old capital", "Barabati Fort", 4.2),
    ("Sambalpur", "Odisha", "culture", "Best season: Oct-Mar", 2200, "Western Odisha", "Hirakud Dam", 4.1),
    ("Rourkela", "Odisha", "culture", "Best season: Oct-Mar", 2500, "Steel city", "Rourkela", 4.0),
    
    # PUNJAB
    ("Amritsar", "Punjab", "religious", "Best season: Oct-Mar", 3500, "Golden Temple", "Golden Temple", 4.9),
    ("Chandigarh", "Punjab", "culture", "Best season: Oct-Mar", 4500, "Beautiful city", "Rock Garden", 4.5),
    ("Ludhiana", "Punjab", "culture", "Best season: Oct-Mar", 3000, "Industrial city", "Gurudwara", 4.0),
    ("Jalandhar", "Punjab", "culture", "Best season: Oct-Mar", 2800, "Sports city", "Devi Talab", 4.1),
    ("Patiala", "Punjab", "culture", "Best season: Oct-Mar", 2500, "Patiala peg", "Qila Mubarak", 4.3),
    
    # RAJASTHAN
    ("Jaipur", "Rajasthan", "culture", "Best season: Oct-Mar", 4500, "Pink City", "Hawa Mahal", 4.7),
    ("Udaipur", "Rajasthan", "culture", "Best season: Oct-Mar", 4500, "City of Lakes", "Lake Palace", 4.8),
    ("Jodhpur", "Rajasthan", "culture", "Best season: Oct-Mar", 3800, "Blue City", "Mehrangarh Fort", 4.7),
    ("Jaisalmer", "Rajasthan", "desert", "Best season: Oct-Mar", 4000, "Golden City", "Jaisalmer Fort", 4.8),
    ("Pushkar", "Rajasthan", "religious", "Best season: Oct-Mar", 3000, "Sacred lake", "Brahma Temple", 4.6),
    ("Bikaner", "Rajasthan", "culture", "Best season: Oct-Mar", 3200, "Camel city", "Junagarh Fort", 4.5),
    ("Ajmer", "Rajasthan", "religious", "Best season: Oct-Mar", 2800, "Sufi shrine", "Ajmer Sharif", 4.7),
    ("Mount Abu", "Rajasthan", "mountain", "Best season: Apr-Jun", 3800, "Hill station", "Dilwara Temples", 4.6),
    ("Chittorgarh", "Rajasthan", "culture", "Best season: Oct-Mar", 3000, "Fort city", "Chittorgarh Fort", 4.6),
    ("Kota", "Rajasthan", "culture", "Best season: Oct-Mar", 2500, "Education hub", "Kota Fort", 4.1),
    
    # SIKKIM
    ("Gangtok", "Sikkim", "mountain", "Best season: Mar-Jun", 4500, "Capital city", "MG Marg", 4.5),
    ("Pelling", "Sikkim", "mountain", "Best season: Mar-Jun", 4000, "Near Khangchendzonga", "Pemayangtse Monastery", 4.6),
    ("Namchi", "Sikkim", "religious", "Best season: Mar-Jun", 3800, "Budd pilgrimage", "Samdruptse", 4.5),
    ("Lachung", "Sikkim", "mountain", "Best season: Mar-Jun", 4200, "Snow destination", "Yumthang Valley", 4.7),
    ("Yuksam", "Sikkim", "culture", "Best season: Mar-Jun", 3500, "First capital", "Dubdi Monastery", 4.4),
    
    # TAMIL NADU
    ("Chennai", "Tamil Nadu", "beach", "Best season: Oct-Mar", 5000, "Capital city", "Marina Beach", 4.4),
    ("Madurai", "Tamil Nadu", "religious", "Best season: Oct-Mar", 3500, "Temple city", "Meenakshi Temple", 4.8),
    ("Kodaikanal", "Tamil Nadu", "mountain", "Best season: Apr-Jun", 4000, "Princess of hills", "Kodaikanal Lake", 4.6),
    ("Ooty", "Tamil Nadu", "mountain", "Best season: Apr-Jun", 4000, "Queen of hills", "Nilgiri Hills", 4.7),
    ("Kanyakumari", "Tamil Nadu", "beach", "Best season: Oct-Mar", 3800, "Tip of India", "Vivekananda Rock", 4.8),
    ("Rameshwaram", "Tamil Nadu", "religious", "Best season: Oct-Mar", 3500, "Pilgrimage site", "Rameshwaram Temple", 4.7),
    ("Yercaud", "Tamil Nadu", "mountain", "Best season: Apr-Jun", 3000, "Salem hills", "Yercaud Lake", 4.3),
    ("Coimbatore", "Tamil Nadu", "culture", "Best season: Oct-Mar", 3500, "Manchester of South", "Velliangiri", 4.2),
    ("Chidambaram", "Tamil Nadu", "religious", "Best season: Oct-Mar", 2800, "Nataraja temple", "Thillai Nataraja", 4.6),
    ("Kumbakonam", "Tamil Nadu", "religious", "Best season: Oct-Mar", 2500, "Temple town", "Mahamaham", 4.5),
    
    # TELANGANA
    ("Hyderabad", "Telangana", "culture", "Best season: Oct-Mar", 4500, "City of Pearls", "Charminar", 4.6),
    ("Warangal", "Telangana", "culture", "Best season: Oct-Mar", 2800, "Historic city", "Warangal Fort", 4.4),
    ("Karimnagar", "Telangana", "culture", "Best season: Oct-Mar", 2500, "Historic town", "Kondagattu", 4.1),
    ("Khammam", "Telangana", "nature", "Best season: Oct-Mar", 2200, "Gateway to tribal", "Khammam Fort", 4.0),
    
    # TRIPURA
    ("Agartala", "Tripura", "culture", "Best season: Oct-Mar", 3000, "Capital city", "Ujjayanta Palace", 4.3),
    ("Unakoti", "Tripura", "religious", "Best season: Oct-Mar", 2800, "Rock cut temples", "Unakoti", 4.4),
    ("Dhalai", "Tripura", "nature", "Best season: Oct-Mar", 2500, "Forest region", "Dhalai", 4.1),
    
    # UTTAR PRADESH
    ("Agra", "Uttar Pradesh", "culture", "Best season: Oct-Mar", 4000, "Taj Mahal city", "Taj Mahal", 4.9),
    ("Varanasi", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 3500, "Spiritual capital", "Kashi Vishwanath", 4.9),
    ("Lucknow", "Uttar Pradesh", "culture", "Best season: Oct-Mar", 3800, "City of Nawabs", "Bara Imambara", 4.6),
    ("Allahabad", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 3000, "Triveni Sangam", "Allahabad Fort", 4.6),
    ("Mathura", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 2800, "Krishna's birthplace", "Dwarkadhish Temple", 4.7),
    ("Vrindavan", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 2500, "Krishna's land", "Banke Bihari", 4.7),
    ("Ayodhya", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 2500, "Ram's birthplace", "Ram Janmabhoomi", 4.6),
    ("Sarnath", "Uttar Pradesh", "religious", "Best season: Oct-Mar", 2200, "Buddha's first sermon", "Dhamek Stupa", 4.6),
    
    # UTTARAKHAND
    ("Dehradun", "Uttarakhand", "culture", "Best season: Mar-Jun", 4000, "Capital city", "Robber's Cave", 4.4),
    ("Nainital", "Uttarakhand", "lake", "Best season: Mar-Jun", 4500, "Lake city", "Naini Lake", 4.7),
    ("Mussoorie", "Uttarakhand", "mountain", "Best season: Apr-Jun", 4500, "Queen of hills", "Kempty Falls", 4.6),
    ("Rishikesh", "Uttarakhand", "adventure", "Best season: Feb-Nov", 3500, "Yoga capital", "Lakshman Jhula", 4.7),
    ("Haridwar", "Uttarakhand", "religious", "Best season: Oct-Mar", 3000, "Ganga aarti", "Har Ki Pauri", 4.7),
    ("Auli", "Uttarakhand", "mountain", "Best season: Nov-Mar", 4500, "Skiing destination", "Auli Ski Resort", 4.8),
    ("Chopta", "Uttarakhand", "mountain", "Best season: Apr-Jun", 3500, "Mini Switzerland", "Tungnath", 4.6),
    ("Jim Corbett", "Uttarakhand", "wildlife", "Best season: Nov-Jun", 5000, "Tiger reserve", "Jim Corbett National Park", 4.7),
    ("Mukteshwar", "Uttarakhand", "mountain", "Best season: Apr-Jun", 3500, "Fruit orchard", "Mukteshwar Temple", 4.4),
    ("Ranikhet", "Uttarakhand", "mountain", "Best season: Apr-Jun", 3800, "Queen's meadow", "Chaubatia Gardens", 4.3),
    
    # WEST BENGAL
    ("Kolkata", "West Bengal", "culture", "Best season: Oct-Mar", 4500, "Cultural capital", "Victoria Memorial", 4.4),
    ("Darjeeling", "West Bengal", "mountain", "Best season: Apr-Jun", 4500, "Queen of Hills", "Tiger Hill", 4.7),
    ("Sundarbans", "West Bengal", "wildlife", "Best season: Sep-Mar", 5500, "Royal Bengal tigers", "Sundarbans National Park", 4.6),
    ("Durgapur", "West Bengal", "culture", "Best season: Oct-Mar", 3000, "Steel city", "Durgapur Steel Plant", 4.1),
    ("Murshidabad", "West Bengal", "culture", "Best season: Oct-Mar", 2500, "Historic city", "Hazarduari Palace", 4.3),
    ("Kalimpong", "West Bengal", "mountain", "Best season: Apr-Jun", 3500, "Hill station", "Deolo Hill", 4.4),
    ("Shantiniketan", "West Bengal", "culture", "Best season: Oct-Mar", 2500, "Rabindranath's home", "Visva-Bharati", 4.4),
    ("Bishnupur", "West Bengal", "culture", "Best season: Oct-Mar", 2200, "Temple town", "Rasmancha", 4.3),
]

# Insert all destinations
added_count = 0
for dest in all_destinations:
    try:
        cur.execute("""
            INSERT INTO destinations (name, state, category, best_season, cost_per_day, description, attractions, rating)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, dest)
        added_count += 1
    except sqlite3.IntegrityError as e:
        print(f"Already exists: {dest[0]} - {dest[1]}")

conn.commit()

# Count total
cur.execute("SELECT COUNT(*) FROM destinations")
total = cur.fetchone()[0]
print(f"\nTotal destinations: {total}")
print(f"Added: {added_count}")

conn.close()
