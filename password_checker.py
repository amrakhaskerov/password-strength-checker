#uzunluq yoxlanilmasi

def check_length(password):
    if len(password) >=12 :
        return 2
    elif len(password) >=8:
        return 1
    else:
        return 0
#boyuk ve kicik herflerin yoxlanilmasi

def check_upper_lower(password):
    if any(herf.isupper() for herf in password) and any(herf.islower() for herf in password):
        return 1
    else:
        return 0
    

#reqemin movcudlugunun yoxlanilmasi
def check_number(password):
    if any(simvol.isdigit() for simvol in password):
        return 1
    else:
        return 0

#special simvollarin yoxlanilmasi
def check_symbol(password):
    symbols ="!@#$%^&*()-_=+[]{};:,.<>?/|\\"
    if any(simvol in symbols for simvol in password):
        return 1
    else:
        return 0


#daxil edilen parolun common passwords siyahisina daxil olmasinin yoxlanilmasi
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
    "microsoft", "google", "apple", "samsung", "huawei", "iphone", "android",
    "nokia", "xiaomi", "oppo", "vivo",

    # Azərbaycan adları (populyar)
    "ali", "veli", "eli", "ahmed", "murad", "nurlan", "ramin", "samir", 
    "kenan", "rashad", "aygun", "gunel", "nigar", "leyla", "sevil", "sabina",
    "arzu", "narmin", "lamia", "ferid", "kamran", "anar", "fuad", "rufat",
    "rauf", "tofig", "emin", "adil", "ayaz", "orxan", "ilkin", "tural"
]
    if password.lower() in common_passwords:
        return -10
    else:
        return 0
    
#parolda ardicil simvollarin yoxlanilmasi
def check_sequences(password):
    bal = 0
    for i in range(len(password) -2):
        seq = password[i:i+3]
        if seq.isdigit() and int(seq[0]) + 1 == int(seq[1]) and int(seq[1]) +1 == int(seq[2]):
            return -2
        if seq.isalpha() and ord(seq[0].lower()) + 1 == ord(seq[1].lower()) and ord(seq[1].lower()) + 1 == ord(seq[2].lower()):
            return -2
    return 0
#parolda 3 eyni simvolun tekrarlanmasini yoxlamaq
def check_repitition(password):
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            return -2
    return 0
        

#Ballarin hesablanmasi
def calculate_strength(password):
    bal = 0
    #uzunluq yoxlanilmasi
    length_score = check_length(password)
    bal+= length_score
    if length_score ==0:
        print("Parolun uzunlugu cox qisadir,minimum 8 simvol istifade edin!")
    #kicik ve boyuk herflerin yoxlanilmasi
    case_score = check_upper_lower(password)
    bal += case_score
    if case_score == 0:
        print("Parolunuzda minimum 1 böyük və kiçik hərf istifadə edin!")
    #reqem yoxlanilmasi
    num_score = check_number(password)
    bal += num_score
    if num_score == 0:
        print("Parolunuzda minimum 1 rəqəm istifadə edin!")
    #Xususi simvol yoxlanilmsi
    sym_score = check_symbol(password)
    bal += sym_score
    if sym_score == 0:
        print("Parolunuzda minimum 1 xusui simvol  istifadə edin!")
    #Genis yayilmis parollar
    common_score = check_common_passwords(password)
    bal+= common_score
    if common_score < 0:
        print("Daxil etdiyiniz parol en genis yayilmis parollar siyahisinda yer alir!")

    #eyni simvollarin tekrarinin yoxlanmasi
    seq_score = check_sequences(password)
    bal += seq_score
    if seq_score < 0:
        print("Parolda eyni simvol 3 ve ya daha cox defe tekrar olunub")

    rep_score = check_repitition(password)
    bal += rep_score
    if rep_score < 0:
        print("Parolda eyni simvol 3 ve ya daha cox defe tekrar olunub")
    

    
    

#parolun gucunun teyin edilmesi
    if bal <= 2:
        strength = "Zəif"
    elif 3 <= bal <= 5:
        strength = "Orta"
    else:
        strength = "Güclü"

    print(f"\n🔒 Şifrənizin gücü: {strength} (Bal: {bal})")

if __name__ == "__main__":
    password = input("🔑 Zəhmət olmasa parolunuzu daxil edin: ")
    calculate_strength(password)




