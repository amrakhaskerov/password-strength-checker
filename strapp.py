import streamlit as st


# Yoxlama funksiyaları


def check_length(password):
    if len(password) >=12 :
        return 2
    elif len(password) >=8:
        return 1
    else:
        return 0

def check_upper_lower(password):
    if any(c.isupper() for c in password) and any(c.islower() for c in password):
        return 1
    else:
        return 0

def check_number(password):
    if any(c.isdigit() for c in password):
        return 1
    else:
        return 0

def check_symbol(password):
    symbols ="!@#$%^&*()-_=+[]{};:,.<>?/|\\"
    if any(c in symbols for c in password):
        return 1
    else:
        return 0

def check_common_passwords(password):
    common_passwords = [
    # Sadə rəqəm kombinasiyaları
    "123", "1234", "12345", "123456", "1234567", "12345678", "123456789", 
    "1234567890", "000000", "111111", "222222", "333333", "444444", "555555",
    "666666", "777777", "888888", "999999", "112233", "121212", "654321",

    # QWERTY klaviatura kombinasiyaları
    "qwerty", "qwerty123", "asdfgh", "zxcvbn", "qazwsx", "1qaz2wsx", "qwertyuiop",

    # Sadə sözlər
    "password", "password1", "passw0rd", "admin", "root", "letmein", "welcome",
    "monkey", "dragon", "shadow", "master", "killer", "superman", "sunshine",
    "princess", "flower", "star", "hacker", "secret", "iloveyou", "love",
    "trustno1", "freedom", "whatever", "hello", "qwe123", "abc123", "abc12345",
    "abcd1234", "mypassword", "test123", "demo", "guest",

    # Adlar
    "michael", "jordan", "ashley", "daniel", "jessica", "charlie", "andrew",
    "david", "james", "john", "robert", "maria", "samantha", "thomas",
    "george", "matthew", "alex", "sarah", "hannah", "william",

    # İdman və hobbi
    "football", "soccer", "basketball", "baseball", "tennis", "pokemon",
    "naruto", "starwars", "harrypotter", "marvel", "spiderman", "superman",
    "batman", "dragonball", "music", "guitar", "rock", "metallica",

    # Rəqəm + söz kombinasiyaları
    "admin123", "user123", "qwerty123", "hello123", "love123", "welcome123",
    "abc123456", "iloveyou123", "test1234", "sunshine123", "dragon123",

    # Azərbaycan konteksti
    "azerbaijan", "azerbaijan123", "azer", "azer123", "azeri", "azeri123",
    "baku", "baku123", "Baku2025", "Baku2020", "ganja", "sumqayit", "naxcivan",
    "qarabag", "qarabag123", "shusha", "turk", "turkiye", "azercell", 
    "bakcell", "nar", "kapitalbank", "pashabank", "neftci", "qebele", "qarabag",
    "xocali", "salam", "salam123", "salam2024", "salam2025",

    # Tarixlər
    "2000", "2001", "2002", "2003", "2004", "2005", "2006", "2007", "2008", 
    "2009", "2010", "2015", "2020", "2021", "2022", "2023", "2024", "2025",
    "1990", "1991", "1992", "1993", "1994", "1995", "1996", "1997", "1998",
    "1999",

    # Klon kombinasiyalar
    "aaaaaa", "bbbbbb", "cccccc", "zzzzzz", "qweqwe", "asdasd", "passpass",
    "login", "login123", "mypc", "mypc123", "internet", "online", "computer",
    "123abc", "321cba", "1password", "2password", "mypassword1",

    # Əlavə çox işlənənlər
    "default", "system", "manager", "manager123", "support", "support123",
    "welcome1", "welcome12", "welcome2024", "summer2024", "winter2024",
    "spring2024", "autumn2024", "covid19", "corona", "pandemic", "hello2024",
    "changeme", "nothing", "something", "everything", "qweasd", "asdf1234",
    "mypc2024", "testing", "testing123", "developer", "coder", "coding",
    "python", "java", "php", "javascript", "linux", "windows", "windows123",
    "microsoft", "google", "apple", "samsung", "huawei", "iphone", "android","123456", "123456789", "12345678", "password", "qwerty", "12345", "111111", "123123", "qwerty123", "1234567890",
"000000", "iloveyou", "admin", "welcome", "monkey", "football", "letmein", "abc123", "dragon", "sunshine",
"princess", "login", "solo", "1q2w3e4r", "master", "hello", "starwars", "qwertyuiop", "passw0rd", "shadow",
"superman", "pokemon", "freedom", "whatever", "trustno1", "123qwe", "654321", "zxcvbnm", "asdfgh", "password1",
"password123", "qazwsx", "mynoob", "test123", "google", "metallica", "batman", "1111", "2222",
"3333", "4444", "5555", "6666", "7777", "8888", "9999", "121212", "112233", "secret",
"mypassword", "password!", "password@", "pass123", "pass1234", "pass12345", "admin123", "administrator", "default", "changeme",
"root", "guest", "system", "qwerty1", "qwerty12", "qwerty1234", "1qaz2wsx", "zaq12wsx", "zaq12wsxc", "user123",
"iloveu", "letmein123", "welcome1", "welcome123", "p@ssword", "p@ssw0rd", "123abc", "abc123456", "soccer", "baseball",
"michael", "jennifer", "charlie", "matthew", "daniel", "jordan", "harley", "buster", "pepper", "ginger",
"taylor", "killer", "summer", "winter", "flower", "loveme", "whatever1", "whatever123", "trustno1!", "trustno1@",
"passw0rd1", "computer", "internet", "online", "123321", "1password", "qwerty666", "qwerty777", "pass123!", "pass123@",
"password2020", "password2021", "password2022", "password2023", "password2024", "admin2024", "root2024", "default2024", "security", "unsecure",
"hacker", "letmeinplease", "shadow1", "shadow123", "mypc123", "mycomputer", "qwerty000", "password000", "password321", "abc321",
"a1b2c3", "biteme", "letme1n", "admin111", "admin222", "administrator1", "administrator123", "000111", "111000", "qwerty2024",
"summer2024", "winter2024", "autumn2024", "spring2024", "passme123", "openup", "giveaccess", "please123", "pleaseletmein", "testtest",
"tester123", "testing123", "password4life", "incorrect", "mypassword1", "mypassword123", "login123", "user1234", "user2024", "default123",
"sunset", "sunrise", "ocean123", "mountain123", "forest123", "river123", "house123", "car123", "phone123", "mobile123",
"qwerty0000", "abcd1234", "abcd0000", "abc000", "xyz123", "xyz321", "passme", "passcode", "passcode123", "welcomehome",
"apple123", "samsung123", "iphone123", "android123", "windows123", "linux123", "ubuntu123", "microsoft", "google123", "bing123",
"yahoo123", "netflix123", "spotify123", "discord123", "telegram123", "whatsapp123", "facebook123", "instagram123", "twitter123", "snapchat123",
"tiktok123", "youtube123", "gmail123", "email123", "mypass", "superpass", "superpass123", "strongpass", "weakpass", "simplepass",
"home123", "work123", "job123", "office123", "desk123", "room123", "door123", "lock123", "unlock123", "key123",
"keypass", "passkey", "secure123", "insecure", "wifi123", "wifipassword", "modem123", "router123", "network123", "internet321",
"passphrase", "adminpanel", "panel123", "rootroot", "master123", "masterkey", "king123", "queen123", "knight123", "joker123",
"batman123", "superman123", "spiderman123", "flash123", "ironman123", "hulk123", "thor123", "pokemon123", "pikachu123", "dragon123",
"dragonfire", "fire123", "water123", "earth123", "air123", "metal123", "wood123", "gold123", "silver123", "bronze123",
"magic123", "wizard123", "witch123", "power123", "energy123", "light123", "dark123", "night123", "day123", "moon123",
"sun123", "star123", "galaxy123", "space123", "planet123", "universe123", "cosmos123", "rocket123", "saturn123", "mars123",
"jupiter123", "venus123", "mercury123", "earth2024", "mars2024", "cosmos2024", "starwars123", "starwars2024", "halo123", "doom123",
"minecraft123", "fortnite123", "roblox123", "steam123", "epic123", "valorant123", "gaming123", "gamer123", "play123", "game123",
"pubg123", "csgo123", "dota123", "lol123", "league123", "warzone123", "battle123", "fight123", "power321", "energy321",
"light321", "dark321", "moon321", "night321", "sun321", "star321", "planet321", "space321", "alien123", "robot123",
"future123", "past123", "history123", "world123", "country123", "city123", "village123", "street123", "home321", "work321",
"job321", "office321", "door321", "room321", "desk321", "mobile321", "phone321", "wifi321", "router321", "network321",
"animal123", "dog123", "cat123", "bird123", "fish123", "lion123", "tiger123", "bear123", "wolf123", "eagle123",
"king2024", "queen2024", "master2024", "admin000", "admin999", "pass999", "password999", "secret999", "login999", "root999",
"summer999", "winter999", "dragon999"
    "nokia", "xiaomi", "oppo", "vivo",

    # Azərbaycan adları (populyar)
    "ali", "veli", "eli", "ahmed", "murad", "nurlan", "ramin", "samir", 
    "kenan", "rashad", "aygun", "gunel", "nigar", "leyla", "sevil", "sabina",
    "arzu", "narmin", "lamia", "ferid", "kamran", "anar", "fuad", "rufat",
    "rauf", "tofig", "emin", "adil", "ayaz", "orxan", "ilkin", "tural","salam", "salam1", "salam12", "salam123", "salam1234", "salam12345", "salam2024", "salam2000", "salam2020", "salam2023",
"baki", "baki1", "baki12", "baki123", "baki1234", "baki2000", "baki2020", "baki2024", "baku123", "baku2020",
"azer", "azer123", "azer2020", "azer2024", "azer2000", "azerbaycan", "azerbaijan", "azeri123", "azeri2020", "azeri2000",
"qarabag", "qarabag1", "qarabag123", "qarabag2020", "karabakh", "karabakh44", "karabakh2020", "shusha", "shusha2020", "shusha123",
"gence123", "sumqayit123", "xirdalan123", "qebele123", "naxcivan123", "lenkeran123", "masalli123", "sabirabad123", "quba123", "qusar123",
"wifi123", "evwifi123", "ev123", "ev1234", "ev12345", "ev2024", "parol", "parol1", "parol12", "parol123",
"parol1234", "123parol", "parol2020", "parol2024", "kod123", "kod2024", "sifre123", "sifre2024", "sifre", "passwordaz",
"qaqa", "qaqa1", "qaqa12", "qaqa123", "qaqash", "qaqawifi", "qaqa2024", "qaqa2000", "qaqa555", "qaqa999",
"canim", "canim1", "canim12", "canim123", "canim1234", "canim2024", "balam", "balam123", "balam2024", "balam2000",
"sevgim", "sevgim1", "sevgim12", "sevgim123", "sevgilim", "sevgilim123", "sevgilim2000", "sevgilim2024", "sevgim2024", "xanim123",
"qardas", "qardas123", "qardas2024", "qardas2000", "qardas55", "qardas777", "qaqawifi123", "qardaswifi", "qardaş123", "qardaş2020",
"azerigirl123", "azeriboy123", "azgirl123", "azboy123", "azman123", "azwoman123", "azfamily123", "azfamily2024", "azturk123", "turk123",
"turk2024", "turk2000", "turk555", "turk777", "turk999", "osman123", "osman2000", "osman2024", "elif123", "elif2000",
"aygun123", "aygun2000", "aygun2024", "aygun1999", "aygun2001", "gunel123", "gunel2000", "gunel2024", "gunel1999", "gunel2001",
"sevil123", "sevil2000", "sevil2024", "sevil1999", "nazim123", "nazim2000", "nazim2024", "nazim1998", "lamia123", "lamia2000",
"lamia2024", "lamia1999", "turkan123", "turkan2000", "turkan2024", "turkan1998", "kenan123", "kenan2001", "kenan2024", "kenan1997",
"ilkin123", "ilkin2000", "ilkin2024", "ilkin1999", "ilkin2001", "tural123", "tural2000", "tural2024", "tural1995", "tural1998",
"murad123", "murad2000", "murad2024", "murad1997", "murad1999", "emin123", "emin2000", "emin2024", "emin1999", "emin1996",
"anar123", "anar1994", "anar2000", "anar2024", "anar1997", "vuqar123", "vuqar1988", "vuqar2000", "vuqar2024", "vuqar1999",
"ferid123", "ferid2000", "ferid2024", "ferid1998", "farid123", "farid2000", "farid2024", "farid1999", "ragim123", "ragim2000",
"ragim2024", "rahim123", "rahim2000", "rahim2024", "rahim1999", "kamran123", "kamran2000", "kamran2024", "kamran1998", "kamran1997",
"elvin123", "elvin2000", "elvin2024", "elvin1999", "elvin1998", "orxan123", "orxan2000", "orxan2024", "orxan1999", "orxan1998",
"mehdi123", "mehdi2000", "mehdi2024", "mehdi1998", "mehdi1999", "sabina123", "sabina2000", "sabina2024", "sabina1999", "sabina1998",
"nigar123", "nigar2000", "nigar2024", "nigar1999", "nigar2001", "ayten123", "ayten2000", "ayten2024", "ayten1999", "ayten1998",
"nelsi123", "nelse123", "nelli123", "nelli2000", "nelli1999", "leyla123", "leyla2000", "leyla2024", "leyla1999", "leyla1998",
"ramil123", "ramil2000", "ramil2024", "ramil1998", "ramil1999", "samir123", "samir2000", "samir2024", "samir1998", "samir1997",
"zahid123", "zahid2000", "zahid2024", "zahid1999", "zahid1997", "behruz123", "behruz2000", "behruz2024", "behruz1999", "behruz1998",
"fuad123", "fuad2000", "fuad2024", "fuad1999", "fuad1997", "ilqar123", "ilqar2000", "ilqar2024", "ilqar1998", "ilqar1999",
"ruslan123", "ruslan2000", "ruslan2024", "ruslan1999", "ruslan1998", "ramin123", "ramin2000", "ramin2024", "ramin1999", "ramin1998",
"vahid123", "vahid2000", "vahid2024", "vahid1999", "vahid1998", "adil123", "adil2000", "adil2024", "adil1999", "adil1997",
"nurlan123", "nurlan2000", "nurlan2024", "nurlan1999", "nurlan1998", "elgiz123", "elgiz2000", "elgiz2024", "elgiz1999", "elgiz1998",
"aykhan123", "aykhan2000", "aykhan2024", "aykhan1999", "aykhan1998", "ulvi123", "ulvi2000", "ulvi2024", "ulvi1999", "ulvi1998",
"eldar123", "eldar2000", "eldar2024", "eldar1999", "eldar1997", "orhan123", "orhan2000", "orhan2024", "orhan1999", "orhan1997",
"ramin2020", "ramin2021", "ramin2022", "ramin2023", "ramin2024", "kenan2020", "kenan2021", "kenan2022", "kenan2023", "ilkin2020",
"ilkin2021", "ilkin2022", "ilkin2023", "ilkin2024", "murad2020", "murad2021", "murad2022", "murad2023", "murad2024", "emin2020",
"emin2021", "emin2022", "emin2023", "emin2024", "tural2020", "tural2021", "tural2022", "tural2023", "tural2024", "nigar2020",
"nigar2021", "nigar2022", "nigar2023", "nigar2024", "aygun2020", "aygun2021", "aygun2022", "aygun2023", "aygun2024"

]
    common_passwords = [p.lower() for p in common_passwords]
    if password.lower() in common_passwords:
        return -10
    else:
        return 0
def check_sequences(password):
    try:
        for i in range(len(password) - 2):
            seq = password[i:i+3]

            # yalnız hərflər üçün
            if all(len(ch) == 1 for ch in seq):  
                if seq.isalpha():
                    if ord(seq[0].lower()) + 1 == ord(seq[1].lower()) and \
                       ord(seq[1].lower()) + 1 == ord(seq[2].lower()):
                        return -1

                # yalnız rəqəmlər üçün
                if seq.isdigit():
                    if int(seq[0]) + 1 == int(seq[1]) and int(seq[1]) + 1 == int(seq[2]):
                        return -1
    except Exception:
        return 0
    return 0

def check_repetition(password):
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            return -2
    return 0


# Güc hesablama funksiyası


def calculate_strength(password):
    bal = 0
    messages = []

    funcs = [
        (check_length, "Parolun uzunluğu çox qısadır, minimum 8 simvol istifadə edin!"),
        (check_upper_lower, "Parolunuzda minimum 1 böyük və kiçik hərf istifadə edin!"),
        (check_number, "Parolunuzda minimum 1 rəqəm istifadə edin!"),
        (check_symbol, "Parolunuzda minimum 1 xüsusi simvol istifadə edin!"),
        (check_common_passwords, "⚠️ Sizin parolunuz Azərbaycan əhalisinin əksəriyyətinin istifadə etdiyi zəif parollardan biridir!!"),
        (check_sequences, "Parolda 3 və ya daha çox ardıcıl simvol istifadə olunub!"),
        (check_repetition, "Parolda eyni simvol 3 və ya daha çox dəfə təkrar olunub!")
    ]

    for func, msg in funcs:
        score = func(password)
        bal += score

        # Düzəliş buradadır:
        if func in [check_length, check_upper_lower, check_number, check_symbol]:
            if score == 0:
                messages.append(msg)
        else:  # digərlərində yalnız mənfi bal olanda
            if score < 0:
                messages.append(msg)

    if bal <= 2:
        strength = "Zəif"
    elif 3 <= bal <= 4:
        strength = "Orta"
    else:
        strength = "Güclü"

    return strength, bal, messages


# Streamlit interfeysi

st.title("🔒 Password Güc Yoxlayıcı")

password = st.text_input("Şifrənizi daxil edin:", type="password")

if password:
    strength, bal, messages = calculate_strength(password)

    # Mesajları göstər
    for msg in messages:
        st.warning(msg)

    # Güc və rənglər
    strength_levels = {
        "Zəif": {"color": "#E60B0B", "progress": 25},
        "Orta": {"color": "#FFA500", "progress": 60},
        "Güclü": {"color": "#4CAF50", "progress": 100}
    }

    color = strength_levels[strength]["color"]
    progress = strength_levels[strength]["progress"]

    # Custom progress bar
    st.markdown(f"""
    <div style="background-color:#f0f0f0; border-radius:12px; padding:3px; margin-top:15px;">
      <div style="width:{progress}%; background-color:{color}; 
                  text-align:center; font-weight:bold; 
                  color:white; padding:6px 0; border-radius:10px;">
        🔑 Şifrənizin gücü: {strength} (Bal: {bal})
      </div>
    </div>
    """, unsafe_allow_html=True)