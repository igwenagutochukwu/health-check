# Health Check

A Python command-line health tracker built while learning conditionals (`if / elif / else`, `and / or`, and `match`).

## What it does

The user enters:
- Name and age
- Weight (kg) and height (m)
- Glasses of water drank today
- Hours of sleep last night
- Steps walked today
- Systolic and diastolic blood pressure
- Body temperature in Celsius

The program then reports:
- BMI and weight category (underweight, normal, overweight, obese)
- Whether daily water and sleep targets were met, and how much is still needed
- Projected steps over 7 and 30 days
- Blood pressure category: normal, elevated, stage 1, stage 2, or hypertensive crisis
- Fever assessment, with a higher-risk warning for children under 5 and adults 65 and over

Checks are ordered most dangerous first, so emergency values are never hidden by a milder category.

## How to run

```bash
python health_check.py
```

## Example

```text
What is your systolic blood pressure? 185
What is your diastolic blood pressure? 90
Your blood pressure is: 185/90 mmHg, this is a hypertensive crisis, seek emergency care immediately.
```

## What I learned

- Taking typed input with `int()` and `float()`
- Cleaning text input with `.strip().title()`
- Using `if / elif / else` for ranges
- Combining conditions with `and` / `or`
- Why condition order matters in triage logic

## Disclaimer

This is a learning project, not medical advice. It does not replace a healthcare professional.
