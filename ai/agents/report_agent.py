from ai.models.state import AgentState

from ai.tools.report_tool import create_report


def report_node(state:AgentState):

    analysis=state["analysis"]

    report=[]

    report.append(

        create_report(analysis)

    )

    report.append("\n")

    if state["intent"]=="stress":

        report.append(

            "Recommendation:\n"

            "Practice relaxation exercises, hydrate well, "

            "and sleep before 11 PM."

        )

    elif state["intent"]=="sleep":

        report.append(

            "Recommendation:\n"

            "Aim for 7-8 hours of sleep."

        )

    elif state["intent"]=="hrv":

        report.append(

            "Recommendation:\n"

            "Continue tracking HRV daily."

        )

    state["response"]="\n".join(report)

    return state