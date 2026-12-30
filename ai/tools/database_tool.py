import random


def get_patient_data(user_id):

    return {

        "rr_intervals": [

            random.randint(760,900)

            for _ in range(120)

        ],

        "heart_rate": random.randint(65,95),

        "sleep_hours": round(random.uniform(5,8),2),

        "steps": random.randint(3000,12000)

    }