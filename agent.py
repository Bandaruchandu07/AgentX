from tools import search_news, search_research


class CompetitiveAgent:

    def __init__(self):

        self.news = []
        self.research = []
        self.observations = []
        self.steps = []


    # ==============================
    # 🧠 REASON
    # ==============================

    def reason(self):

        if len(self.news) == 0:

            return "SEARCH_NEWS"

        elif len(self.research) == 0:

            return "SEARCH_RESEARCH"

        else:

            return "GENERATE_INSIGHT"


    # ==============================
    # 🤖 RUN AGENT
    # ==============================

    def run(self, topic):

        while True:

            # ----------------------
            # 1. REASON
            # ----------------------

            action = self.reason()

            self.steps.append(
                f"🧠 REASON: Next action = {action}"
            )


            # ----------------------
            # 2. ACT
            # ----------------------

            if action == "SEARCH_NEWS":

                self.steps.append(
                    "🔧 ACT: Searching latest news..."
                )

                results = search_news(topic)

                self.news = results

                self.observations.extend(
                    results
                )


            elif action == "SEARCH_RESEARCH":

                self.steps.append(
                    "🔧 ACT: Searching research papers..."
                )

                results = search_research(topic)

                self.research = results

                self.observations.extend(
                    results
                )


            # ----------------------
            # 3. OBSERVE
            # ----------------------

            if action != "GENERATE_INSIGHT":

                self.steps.append(
                    f"👀 OBSERVE: "
                    f"Found {len(results)} results"
                )


            # ----------------------
            # 4. CHECK COMPLETION
            # ----------------------

            if action == "GENERATE_INSIGHT":

                self.steps.append(
                    "🧠 REASON: "
                    "Enough information collected."
                )

                self.steps.append(
                    "✅ TASK COMPLETED"
                )

                break


        return {
            "news": self.news,
            "research": self.research,
            "observations": self.observations,
            "steps": self.steps
        }