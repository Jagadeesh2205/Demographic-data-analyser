from pathlib import Path

import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv(Path(__file__).resolve().parent / "adult.data.csv")

    race_count = df["race"].value_counts()
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)
    percentage_bachelors = round(
        (df["education"] == "Bachelors").mean() * 100, 1
    )

    higher_education = df["education"].isin(
        ["Bachelors", "Masters", "Doctorate"]
    )
    higher_education_rich = round(
        (df.loc[higher_education, "salary"] == ">50K").mean() * 100, 1
    )
    lower_education_rich = round(
        (df.loc[~higher_education, "salary"] == ">50K").mean() * 100, 1
    )

    min_work_hours = df["hours-per-week"].min()
    min_workers = df.loc[df["hours-per-week"] == min_work_hours]
    rich_percentage = round((min_workers["salary"] == ">50K").mean() * 100, 1)

    country_percentage = (
        df["salary"].eq(">50K").groupby(df["native-country"]).mean() * 100
    )
    highest_earning_country = country_percentage.idxmax()
    highest_earning_country_percentage = round(country_percentage.max(), 1)

    top_IN_occupation = df.loc[
        (df["native-country"] == "India") & (df["salary"] == ">50K"),
        "occupation",
    ].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(
            "Percentage with higher education that earn >50K:",
            f"{higher_education_rich}%",
        )
        print(
            "Percentage without higher education that earn >50K:",
            f"{lower_education_rich}%",
        )
        print(f"Minimum number of hours worked: {min_work_hours} hours/week")
        print(
            "Percentage of the people who work the minimum number of hours "
            f"per week that earn >50K: {rich_percentage}%"
        )
        print(
            "Country with the highest percentage of rich:",
            highest_earning_country,
        )
        print(
            "Highest percentage of rich people in country:",
            f"{highest_earning_country_percentage}%",
        )
        print(f"Top occupations in India: {top_IN_occupation}")

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }
