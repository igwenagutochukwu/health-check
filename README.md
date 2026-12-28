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
