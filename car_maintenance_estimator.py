# -------------------------------
# Car Maintenance Cost Estimator
# -------------------------------
# Author: ChatGPT (GPT-5)
# Version: 1.0
# Description:
#   Estimates monthly car maintenance costs and gives insights
#   based on car brand, age, kilometers driven, and condition.
# -------------------------------

def get_base_service_cost(brand: str):
    """Return average annual service cost by brand (in ₹)."""
    brand_costs = {
        "Maruti Suzuki": 8000,
        "Hyundai": 10000,
        "Honda": 12000,
        "Toyota": 11000,
        "Mahindra": 13000,
        "Tata": 10000,
        "Volkswagen": 18000,
        "BMW": 45000
    }
    return brand_costs.get(brand, 12000)  # Default average if brand not found


def get_multiplier_age(age: int):
    if age <= 3:
        return 0.8
    elif age <= 6:
        return 1.0
    elif age <= 10:
        return 1.3
    else:
        return 1.6


def get_multiplier_km(km: int):
    if km < 40000:
        return 0.9
    elif km <= 80000:
        return 1.0
    elif km <= 120000:
        return 1.2
    else:
        return 1.5


def get_multiplier_condition(condition: str):
    condition = condition.lower()
    if condition == "excellent":
        return 0.9
    elif condition == "poor":
        return 1.3
    else:
        return 1.0


def maintenance_estimate(brand, age, km, condition):
    base = get_base_service_cost(brand)
    age_mult = get_multiplier_age(age)
    km_mult = get_multiplier_km(km)
    cond_mult = get_multiplier_condition(condition)

    annual_cost = base * age_mult * km_mult * cond_mult
    monthly_cost = round(annual_cost / 12, 2)

    # Maintenance level indicator
    if monthly_cost < 900:
        status = "Low Maintenance Expected"
    elif monthly_cost < 1500:
        status = "Moderate Maintenance Expected"
    else:
        status = "High Maintenance Expected"

    # Insights
    insights = []
    km_to_next_service = 10000 - (km % 10000)
    if km_to_next_service < 4000:
        insights.append(f"Next major service due in approximately {km_to_next_service} km.")
    if km > 40000 * (age / 5):
        insights.append("Expected tire replacement soon.")
    if km > 60000:
        insights.append("Brake pad inspection recommended.")
    if age > 4:
        insights.append("Battery health check recommended.")

    return {
        "Brand": brand,
        "Car Age (years)": age,
        "Kilometers Driven": km,
        "Condition": condition.capitalize(),
        "Estimated Monthly Maintenance (₹)": monthly_cost,
        "Status": status,
        "Insights": insights or ["No immediate maintenance expected."]
    }


# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    print("🔧 Car Maintenance Cost Estimator 🔧")
    brand = input("Enter car brand (e.g., Honda, Maruti Suzuki): ")
    age = int(input("Enter car age (years): "))
    km = int(input("Enter kilometers driven: "))
    condition = input("Enter condition (Excellent / Average / Poor): ")

    result = maintenance_estimate(brand, age, km, condition)

    print("\n--- Maintenance Report ---")
    for key, value in result.items():
        if key != "Insights":
            print(f"{key}: {value}")
    print("Insights:")
    for tip in result["Insights"]:
        print(f" - {tip}")
