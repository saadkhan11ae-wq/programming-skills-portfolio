quiz_data = {
    "France": "Paris", "Germany": "Berlin", "Italy": "Rome",
    "Spain": "Madrid", "United Kingdom": "London", "Netherlands": "Amsterdam",
    "Belgium": "Brussels", "Austria": "Vienna", "Portugal": "Lisbon", "Greece": "Athens"
}

score = 0
for country, capital in quiz_data.items():
    answer = input(f"What is the capital of {country}? ").strip()
    if answer.lower() == capital.lower():
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong. The correct answer is {capital}.\n")

print(f"Quiz finished! Your final score is {score}/{len(quiz_data)}.")