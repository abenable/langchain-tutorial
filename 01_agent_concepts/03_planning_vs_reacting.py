"""03 - Compare a planning agent (looks ahead) vs a reactive agent (acts now)."""


def get_weather(city: str) -> str:
    return f"sunny in {city}"


def get_traffic(origin: str) -> str:
    return f"light traffic from {origin}"


def planning_agent(trip: dict):
    """Plan all steps first, then execute."""
    plan = [
        ("get_weather", {"city": trip["destination"]}),
        ("get_traffic", {"origin": trip["origin"]}),
    ]
    print(f"Plan: {plan}")
    results = []
    for tool, args in plan:
        results.append((tool, args, globals()[tool](**args)))
    return results


def reactive_agent(trip: dict):
    """Decide one step at a time based on observations."""
    results = []
    results.append(("get_weather", {"city": trip["destination"]},
                    get_weather(trip["destination"])))
    # The next step could depend on the observation
    if trip["origin"]:
        results.append(("get_traffic", {"origin": trip["origin"]},
                        get_traffic(trip["origin"])))
    return results


if __name__ == "__main__":
    trip = {"origin": "home", "destination": "office"}
    print("-- Planning agent --")
    print(planning_agent(trip))

    print("\n-- Reactive agent --")
    print(reactive_agent(trip))
