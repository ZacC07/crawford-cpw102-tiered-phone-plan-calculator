"""Extend your phone bill lab with premium membership and tiered pricing."""
# NOTE: I believe my partner has the repository, but I dont remember who I was paired with, so i'll recreate it, hopefully thats ok

DATA_LOWER_BOUND = 10
DATA_HIGHER_BOUND = 20

BASE_RATE_LOW = 2.00
BASE_RATE_HIGH = 3.00

PREMIUM_RATE_LOW = 1.00
PREMIUM_RATE_HIGH = 2.00


def exceeds_data_limit(data_used):
    """Return True when data_used exceeds 10 GB; otherwise return False.

    Reuse your lab's Boolean-returning function here.
    """
    if data_used > 10:
        return False
    return True


def get_overage_rate(data_used, has_premium):
    """Return the numeric rate for every overage GB.

    data_used is total usage in GB; has_premium is a Boolean.

    Total data used           Regular    Premium
    10 GB or less                0          0
    More than 10, up to 20       2          1
    More than 20                 3          2

    Use if-elif-else for tiers and a nested decision for membership.
    Return the rate rather than printing it.
    """
    

    data_overused = data_used - DATA_LOWER_BOUND
    if data_used < DATA_LOWER_BOUND:
        return 0
    elif data_used <= DATA_HIGHER_BOUND:
        return data_overused * (PREMIUM_RATE_LOW if has_premium else BASE_RATE_LOW)
    else:
        return data_overused * (PREMIUM_RATE_HIGH if has_premium else BASE_RATE_HIGH)


def main():
    """Keep your lab's inputs, calculations, and messages together here.

    Add the premium input and convert it to a Boolean.
    Call exceeds_data_limit() in a decision.
    Use get_overage_rate() instead of the fixed $2 rate.
    Add the premium recommendation described in the README.
    """

    data_used = float(input("how much data did you use (GB)?: "))
    base_plan_cost = float(input("base plan cost?: "))
    has_premium_string = str.lower(input("do you have a premium membership (yes/no)?: "))

    if has_premium_string == 'no':
        has_premium = False

    if has_premium_string == 'yes':
        has_premium = True

    print()

    if data_used < DATA_LOWER_BOUND:
        print("you are within your limit")
        print(f"you are 0 GB over your limit")
        print(f"Overage rate: $0.00 per GB")
        print(f"Overage cost: $0.00")
        print(f"Total cost: ${base_plan_cost:.2f}")
    elif data_used <= DATA_HIGHER_BOUND:
        rate = PREMIUM_RATE_LOW if has_premium else BASE_RATE_LOW
        overage_price = get_overage_rate(data_used,has_premium)
        print(f"you are {data_used - DATA_LOWER_BOUND} GB over your limit")
        print("Moderate extra usage")
        print(f"Overage rate: ${rate:.2f} per GB")
        print(f"Overage cost: ${overage_price:.2f}")
        print(f"Total cost: ${base_plan_cost + overage_price:.2f}")
        if not has_premium:
            print("we recommend switching to a premium plan!")
    else:
        rate = PREMIUM_RATE_HIGH if has_premium else BASE_RATE_HIGH
        overage_price = get_overage_rate(data_used,has_premium)
        print(f"you are {data_used - DATA_LOWER_BOUND} GB over your limit")
        print("High extra usage")
        print(f"Overage rate: ${rate:.2f} per GB")
        print(f"Overage cost: ${overage_price:.2f}")
        print(f"Total cost: ${base_plan_cost + overage_price:.2f}")
        if not has_premium:
            print("we recommend switching to a premium plan!")
    




# Keep this guard: importing functions for tests must not prompt for input.
if __name__ == "__main__":
    main()
