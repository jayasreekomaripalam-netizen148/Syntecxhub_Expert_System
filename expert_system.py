class Rule:
    def __init__(self, name, conditions, conclusion):
        self.name = name
        self.conditions = conditions
        self.conclusion = conclusion


class ExpertSystem:
    def __init__(self, facts, rules):
        self.facts = set(facts)
        self.rules = rules
        self.reasoning_log = []

    def forward_chain(self):
        self.reasoning_log.append("=== FORWARD CHAINING STARTED ===")
        self.reasoning_log.append(f"Initial facts: {sorted(self.facts)}")

        changed = True

        while changed:
            changed = False

            for rule in self.rules:
                if rule.conclusion in self.facts:
                    continue

                if all(condition in self.facts for condition in rule.conditions):
                    self.facts.add(rule.conclusion)
                    changed = True

                    message = (
                        f"Rule fired: {rule.name} | "
                        f"Conditions: {', '.join(rule.conditions)} | "
                        f"Conclusion: {rule.conclusion}"
                    )

                    self.reasoning_log.append(message)

        self.reasoning_log.append("=== FORWARD CHAINING COMPLETED ===")
        self.reasoning_log.append(f"Final facts: {sorted(self.facts)}")

    def show_reasoning_log(self):
        print("\n" + "=" * 70)
        print("                    REASONING LOG")
        print("=" * 70)

        for step, log in enumerate(self.reasoning_log, start=1):
            print(f"{step}. {log}")

    def show_facts(self):
        print("\n" + "=" * 70)
        print("                    DERIVED FACTS")
        print("=" * 70)

        for fact in sorted(self.facts):
            print(f"- {fact}")


def main():
    print("=" * 70)
    print("                    EXPERT SYSTEM")
    print("             FORWARD-CHAINING RULE ENGINE")
    print("=" * 70)

    facts = {
        "fever",
        "cough"
    }

    rules = [
        Rule(
            "R1",
            ["fever", "cough"],
            "possible_flu"
        ),
        Rule(
            "R2",
            ["possible_flu"],
            "needs_rest"
        ),
        Rule(
            "R3",
            ["needs_rest"],
            "stay_home"
        ),
        Rule(
            "R4",
            ["fever"],
            "high_temperature"
        ),
        Rule(
            "R5",
            ["high_temperature", "cough"],
            "monitor_health"
        ),
        Rule(
            "R6",
            ["monitor_health", "needs_rest"],
            "consult_doctor"
        )
    ]

    system = ExpertSystem(facts, rules)

    system.forward_chain()
    system.show_facts()
    system.show_reasoning_log()

    print("\n" + "=" * 70)
    print("                    SYSTEM FINISHED")
    print("=" * 70)


if __name__ == "__main__":
    main()
