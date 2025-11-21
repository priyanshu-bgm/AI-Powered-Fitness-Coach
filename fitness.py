import time

class FitnessCoachAI:
    def __init__(self):
        # --- THE KNOWLEDGE BASE ---
        # This acts as the 'brain' of the expert system containing workout rules
        self.workouts = {
            "weight_loss": {
                "beginner": "30 mins Brisk Walking + 15 mins Bodyweight Circuit (Squats, Pushups, Lunges)",
                "intermediate": "20 mins HIIT Cardio + 30 mins Strength Training",
                "advanced": "45 mins Running + 20 mins High-Intensity Interval Training (HIIT)"
            },
            "muscle_gain": {
                "beginner": "Full Body Strength (3 sets of 10: Bench Press, Squats, Deadlifts)",
                "intermediate": "Upper/Lower Split (Focus on Hypertrophy 8-12 reps)",
                "advanced": "Push/Pull/Legs Split (Heavy Compound Movements 5-8 reps)"
            },
            "endurance": {
                "beginner": "Jogging (Alternate 2 mins walk, 2 mins run) for 20 mins",
                "intermediate": "5k Run at steady pace + Core stability exercises",
                "advanced": "10k Run + Plyometrics (Jump squats, Box jumps)"
            }
        }
        
        self.diet_tips = {
            "weight_loss": "Focus on Caloric Deficit. Prioritize protein and fiber. Reduce sugar intake.",
            "muscle_gain": "Focus on Caloric Surplus. High protein (1.6g per kg of bodyweight). Carbs for energy.",
            "endurance": "High Carbohydrate intake for fuel. Hydration is key. Moderate protein."
        }

    def get_user_input(self):
        print("\n--- WELCOME TO YOUR AI FITNESS COACH ---")
        print("I will analyze your stats and generate a plan.\n")
        
        try:
            self.name = input("Enter your name: ")
            self.age = int(input("Enter your age: "))
            self.weight = float(input("Enter your weight (kg): "))
            self.height = float(input("Enter your height (cm): "))
            
            print("\nSelect your primary goal:")
            print("1. Lose Weight")
            print("2. Build Muscle")
            print("3. Improve Endurance")
            goal_choice = input("Enter 1, 2, or 3: ")
            
            self.goal_map = {"1": "weight_loss", "2": "muscle_gain", "3": "endurance"}
            self.goal = self.goal_map.get(goal_choice, "weight_loss") # Default to weight loss if invalid

            print("\nSelect your fitness level:")
            print("1. Beginner")
            print("2. Intermediate")
            print("3. Advanced")
            level_choice = input("Enter 1, 2, or 3: ")
            
            self.level_map = {"1": "beginner", "2": "intermediate", "3": "advanced"}
            self.level = self.level_map.get(level_choice, "beginner")

        except ValueError:
            print("\n[ERROR] Please enter valid numbers for age, weight, and height.")
            return False
        return True

    def calculate_metrics(self):
        # BMI Calculation
        height_m = self.height / 100
        self.bmi = round(self.weight / (height_m ** 2), 2)
        
        # BMI Category Logic
        if self.bmi < 18.5:
            self.bmi_category = "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            self.bmi_category = "Normal Weight"
        elif 25 <= self.bmi < 29.9:
            self.bmi_category = "Overweight"
        else:
            self.bmi_category = "Obese"

    def generate_plan(self):
        print("\n" + "="*40)
        print(f"ANALYZING DATA FOR {self.name.upper()}...")
        time.sleep(1.5) # Simulating "AI processing" time
        print("="*40)
        
        # 1. Health Report
        print(f"\n[HEALTH REPORT]")
        print(f"• BMI: {self.bmi} ({self.bmi_category})")
        
        # 2. Workout Recommendation (Inference Engine)
        plan = self.workouts[self.goal][self.level]
        print(f"\n[RECOMMENDED WORKOUT PLAN]")
        print(f"• Goal: {self.goal.replace('_', ' ').title()}")
        print(f"• Level: {self.level.title()}")
        print(f"• Routine: {plan}")
        
        # 3. Diet Recommendation
        diet = self.diet_tips[self.goal]
        print(f"\n[DIET STRATEGY]")
        print(f"• Tip: {diet}")
        
        # 4. Dynamic Advice based on BMI
        if self.bmi > 25 and self.goal == "muscle_gain":
            print("\n[AI NOTE]: Since your BMI indicates Overweight, consider a 'Body Recomposition' approach (Build muscle while slowly losing fat).")
        elif self.bmi < 18.5 and self.goal == "weight_loss":
            print("\n[WARNING]: Your BMI is low. Weight loss is not recommended. Please consult a doctor.")

        print("\n" + "="*40)

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    bot = FitnessCoachAI()
    if bot.get_user_input():
        bot.calculate_metrics()
        bot.generate_plan()