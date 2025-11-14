import argparse


def calculate_age(birth_year, current_year=2025):  
    age = current_year - birth_year
    return age

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=
                                     "Assesses age based on birth year")
    parser.add_argument("birth_year", type=int, help="Year of birth")
    parser.add_argument("--current-year", type=int, default=2025, help=
                        "Current year (default: 2025)")
    
    args = parser.parse_args()
    age = calculate_age(args.birth_year, args.current_year)
    print(f"Age: {age}")