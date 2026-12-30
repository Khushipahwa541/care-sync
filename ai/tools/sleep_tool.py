def analyze_sleep(data):

    hrs=data["sleep_hours"]

    if hrs>=8:

        quality="Excellent"

    elif hrs>=7:

        quality="Good"

    elif hrs>=6:

        quality="Fair"

    else:

        quality="Poor"

    return{

        "sleep_hours":hrs,

        "sleep_quality":quality
    }