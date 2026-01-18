print("🎬 Welcome to Movie Recommendation System")

genre = input("Enter your favorite genre (action / comedy / romance): ").lower()

if genre == "action":
    print("Recommended movies:")
    print("- Yodha")
    print("- Pushpa 2")
    print("- Fighter")

elif genre == "comedy":
    print("Recommended movies:")
    print("- Mastiii 4")
    print("- Golmaal")
    print("- Bad man")

elif genre == "romance":
    print("Recommended movies:")
    print("- Titanic")
    print("- Dilwale Dulhania Le Jayenge")
    print("- Aashiqui 2")

else:
    print("Sorry, we don't have recommendations for this genre.")