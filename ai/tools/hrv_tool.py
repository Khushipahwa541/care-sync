import math


def calculate_hrv(data):

    rr = data["rr_intervals"]

    if len(rr) < 2:

        return {
            "rmssd":0,
            "sdnn":0
        }

    diff=[]

    for i in range(1,len(rr)):

        diff.append(

            rr[i]-rr[i-1]

        )

    rmssd=math.sqrt(

        sum(

            x*x

            for x in diff

        )/len(diff)

    )
    mean=sum(rr)/len(rr)

    sdnn=math.sqrt(

        sum(
            (x-mean)**2
            for x in rr
        )/len(rr)

    )
    return{

        "rmssd":round(rmssd,2),
        "sdnn":round(sdnn,2)
    }