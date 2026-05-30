from datetime import datetime

def get_user_info():
    name = input("Please enter your name: ")
    mood = input("How are you feeling today? (e.g. happy, sad, neutral): ")
    energy_level = input("What is your energy level today? (e.g. high, medium, low): ")
    return name, mood, energy_level

def get_advice(mood, energy_level):
    if mood == "happy" and energy_level == "high":
        return "You're on top of the world! Keep shining and make the most of your day."
    elif mood == "sad" and energy_level == "low":
        return "Don't worry, things will get better. Take some time to relax and recharge."
    elif mood == "neutral" and energy_level == "medium":
        return "You're doing great! Keep a steady pace and make progress towards your goals."
    else:
        return "Remember to take care of yourself and stay positive."

def main():
    name, mood, energy_level = get_user_info()
    advice = get_advice(mood, energy_level)
    current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Hello, {name}! The current date and time is: {current_datetime}")
    print(f"Your daily advice is: {advice}")

if __name__ == "__main__":
    main()