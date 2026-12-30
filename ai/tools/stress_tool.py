def calculate_stress(data,hrv):

    rmssd=hrv["rmssd"]

    hr=data["heart_rate"]

    score=0

    score+=max(

        0,

        70-rmssd

    )

    score+=max(

        0,

        hr-70

    )

    score=min(

        100,

        score

    )

    if score<30:

        level="Low"

    elif score<60:

        level="Moderate"

    else:

        level="High"

    return{

        "stress_score":round(score),

        "stress_level":level,

        "heart_rate":hr
    }