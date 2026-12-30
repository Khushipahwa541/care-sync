class SleepAnalyzer:

    def analyze(self,
                sleep_hours):

        if sleep_hours >= 8:

            quality = "Excellent"

        elif sleep_hours >= 7:

            quality = "Good"

        elif sleep_hours >= 6:

            quality = "Fair"

        else:

            quality = "Poor"

        return {

            "sleep_hours":

                sleep_hours,

            "sleep_quality":

                quality

        }