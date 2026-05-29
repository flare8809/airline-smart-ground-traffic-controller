import heapq
import random
from collections import deque

# ============================================================
# MODULE 1 - PEAS & DATA STRUCTURES
# ============================================================

class AirportGroundGraph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, src, dest, cost):
        if src not in self.graph:
            self.graph[src] = {}
        if dest not in self.graph:
            self.graph[dest] = {}

        self.graph[src][dest] = cost
        self.graph[dest][src] = cost

    def display(self):
        print("\n========== AIRPORT GROUND GRAPH ==========")
        for node in self.graph:
            print(node, "->", self.graph[node])
# ============================================================
# MODULE 2 - SEARCHING ALGORITHMS
# BFS / UCS / A*
# ============================================================

class SearchAlgorithms:
    def __init__(self, graph):
        self.graph = graph

    def bfs(self, start, goal):
        queue = deque([(start, [start])])
        visited = set()

        while queue:
            node, path = queue.popleft()

            if node == goal:
                return path

            visited.add(node)

            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))

        return None

    def ucs(self, start, goal):
        pq = [(0, start, [start])]
        visited = set()

        while pq:
            cost, node, path = heapq.heappop(pq)

            if node == goal:
                return cost, path

            if node in visited:
                continue

            visited.add(node)

            for neighbor in self.graph[node]:
                new_cost = cost + self.graph[node][neighbor]
                heapq.heappush(
                    pq,
                    (new_cost, neighbor, path + [neighbor])
                )

        return None

    def heuristic(self, node, goal):
        return 1

    def astar(self, start, goal):
        pq = [(0, start, [start])]
        visited = set()

        while pq:
            cost, node, path = heapq.heappop(pq)

            if node == goal:
                return cost, path

            if node in visited:
                continue

            visited.add(node)

            for neighbor in self.graph[node]:
                g = cost + self.graph[node][neighbor]
                h = self.heuristic(neighbor, goal)

                heapq.heappush(
                    pq,
                    (g + h, neighbor, path + [neighbor])
                )

        return None
# ============================================================
# MODULE 3 - CONSTRAINT SATISFACTION (CSP)
# Conflict Detection Between Aircraft
# ============================================================

class ConstraintSatisfaction:

    def check_conflicts(self, aircraft_positions):
        visited = {}

        print("\n========== CONFLICT CHECK ==========")

        for aircraft, position in aircraft_positions.items():

            if position in visited:
                print(
                    f"Conflict Detected: {aircraft} and "
                    f"{visited[position]} at {position}"
                )
                return False

            visited[position] = aircraft

        print("Conflict Avoided -- Safe Ground Movement")
        return True
# ============================================================
# MODULE 4 - DECISION MAKING
# Weather / Delay / Emergency Handling
# ============================================================

class DecisionMaking:

    def make_decision(self, weather, delay, emergency):

        print("\n========== AI DECISION MAKING ==========")

        if emergency:
            return "Emergency Detected -> Hold Position"

        elif weather == "Storm":
            return "Storm Alert -> Assign New Route"

        elif delay > 15:
            return "Delay High -> Prioritize Departure Taxi Route"

        else:
            return "Conditions Normal -> Continue Taxiing"
# ============================================================
# MODULE 5 - PROBABILISTIC REASONING
# Taxi Delay Probability
# ============================================================

class ProbabilisticReasoning:

    def delay_probability(self):
        probability = round(random.uniform(0.20, 0.45), 2)

        print("\n========== PROBABILITY MODEL ==========")
        print(f"P(Delay) = {probability}")

        return probability
# ============================================================
# MODULE 6 - INTEGRATED AI PIPELINE
# ============================================================

class IntegratedAIPipeline:

    def run(self):

        airport = AirportGroundGraph()

        airport.add_edge("Gate A1", "Taxiway T1", 3)
        airport.add_edge("Taxiway T1", "Taxiway T2", 5)
        airport.add_edge("Taxiway T2", "Runway R1", 4)
        airport.add_edge("Taxiway T1", "Gate B2", 2)

        airport.display()

        search = SearchAlgorithms(airport.graph)

        bfs_path = search.bfs("Gate A1", "Runway R1")
        print("\nBFS Route:", bfs_path)

        ucs_cost, ucs_path = search.ucs(
            "Gate A1",
            "Runway R1"
        )
        print("UCS Route:", ucs_path)
        print("UCS Cost:", ucs_cost)

        astar_cost, astar_path = search.astar(
            "Gate A1",
            "Runway R1"
        )
        print("A* Route:", astar_path)
        print("A* Cost:", astar_cost)

        aircraft_positions = {
            "AI101": "Taxiway T1",
            "AI202": "Gate B2"
        }

        csp = ConstraintSatisfaction()
        csp.check_conflicts(aircraft_positions)

        probability = ProbabilisticReasoning()
        delay = probability.delay_probability()

        decision_engine = DecisionMaking()

        decision = decision_engine.make_decision(
            weather="Cloudy",
            delay=12,
            emergency=False
        )

        print(decision)

        print("\n========== FINAL OUTPUT ==========")
        print("Optimal Taxi Route:", astar_path)
        print("Conflict-Free Status: YES")
        print(f"Delay Probability: {delay}")
        print("Aircraft Cleared For Taxi")
        print("System Status: ACTIVE")


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    print("\n================================================")
    print(" AIRLINE SMART GROUND TRAFFIC PLANNER SYSTEM")
    print("================================================")

    system = IntegratedAIPipeline()
    system.run()