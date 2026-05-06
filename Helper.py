def process_name(text):
    return text.strip().capitalize()

def validate_name(name, min_len = 2, max_len = 50):
    if not name or len(name) < min_len:
        return f'სეხელი უნდა იქოს მინიმუმ {min_len} სიმბოლო'
    if len(name)  > max_len:
        return f'სახელი არ უნდა იყოს {max_len} სიმბოლოზე მეტი'
    return None

def validate_age(age):
    age = int(age)
    if 1 <= age <= 120:
        return None
    return "ასაკი უნდა იყოს 1-დან 120-მდე."

def validate_email(email):
    if "@" in email and "." in email:
        return None
    return "ელ-ფოსტის ფორმატი არასწორია."

def validate_email(email):
    if "@" in email and "." in email:
        return None
    return "ელ-ფოსტის ფორმატი არასწორია."
    
def make_greeting(name, lang):
    if lang == "ka":
        return f"გამარჯობა, {name}!"
    return f"Hello, {name}!" 

def analyze_user(name, surname, age, email):
    age = int(age)
    
    if age <= 12:
        group = "Child"
    elif age <= 17:
        group = "Teenager"
    elif age <= 64:
        group = "Adult"
    else:
        group = "Senior"

    return {
        "full_name": f"{name} {surname}",
        "name_length": len(name),
        "first_letter": name[0].upper() if name else "",
        "age_group": group,
        "email_domain": email.split("@")[-1] if "@" in email else ""
    } 