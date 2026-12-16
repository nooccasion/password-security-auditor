import string

def check_length(password):
    return len(password) >= 12
def check_uppercase(password):
    return any(char.isupper() for char in password)
def has_lowercase(password):
    return any(char.islower() for char in password)
def has_number(password):
    return any(char.isdigit() for char in password)
def has_special_character(password):
    return any(char in string.punctuation for char in password)
def analyze_password(password):
    results = {
        "length": check_length(password),
        "uppercase": has_uppercase(password),
        "lowercase": has_lowercase(password),
        "number": has_number(password),
        "special_character": has_special_character(password)
    

    }
    return results

def calculate_score(results):
    score = sum(result.values())

    return score


def get_strength(score):
    if score <= 2:
        return "weak"
    elif score <= 3:
        return "medium"
    elif score == 4:
        return "strong"
    else:
        return "really strong"


def generate_report(password):
    results = analyze_password(password)
    score = calculate_score(results)
    strength = get_strength(score)
    
    report = {
        "score": score, "maximum_score": 5, "strength": strength, "checks": results
    }
    return report





if __name__ == "__main__":
    password = input("Enter a password: ")
    report = generate_report(password)
    

    print ("\nPassword Analysis")
    print("------------------")
    print(f"Strength: {report['strength']}")
    print(f"Score: {report['score']}/5")

    for check, passed in report["checks"].items();
        print(f"{check}: {'Passed' if passed else 'Failed'}")
