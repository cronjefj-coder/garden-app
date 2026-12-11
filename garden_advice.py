# main function to initiate application
def main():
    '''
    Function to run initial user unput and main application.

    Returns: Prints out advice based on user input.
    '''
    season = input("Enter the season (eg. 'summer', 'winter'): ").strip().lower()
    plant_type = input("Enter the plant type (eg. 'vegetebale', 'fruit'): ").strip().lower()

    advice = season_advice(season) + plant_advice(plant_type)
    print(advice)

# Season advice fucntion
def season_advice(season):
    '''
    Function to allocate season advice.

    Parameters:
    - season: Input from user.

    Returns: Returns the advice to be printed using main().
    '''
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        return "No advice for this season.\n"

# Plant type advice
def plant_advice(plant_type):
    '''
    Function to allocate plant advice.

    Parameters:
    - plant_type: Input from user.

    Returns: returns the advice for use in main().
    '''
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    elif plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        return "No advice for this type of plant."

if __name__ == "__main__":
    main()

# TODO: Examples of possible features to add:
# - Add detailed comments explaining each block of code.
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.
