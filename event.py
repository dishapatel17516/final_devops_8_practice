import sys

def registration(name, category, participants):
    if category == "student":
        fee = 500
    elif category == "faculty":
        fee = 1000
    elif category == "industry_mem":
        fee = 1500
    else:
        fee = 0

    total = fee * participants
    return total

if __name__ == "__main__":
    name = sys.argv[1]
    category = sys.argv[2]
    participants = int(sys.argv[3])

    total = registration(name, category, participants)

    print("Name: ", name)
    print("Registration category: ", category)
    print("Number of participants: ",participants)
    print("Total registration fees:", total)