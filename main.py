from graph import Graph

def main():
    g = Graph()

    g.add_location("Hospital")
    g.add_location("School")
    g.add_location("Mall")
    g.add_location("Park")

    g.add_road("Hospital", "School", 5)
    g.add_road("School", "Mall", 3)
    g.add_road("Mall", "Park", 4)
    g.add_road("Hospital", "Mall", 10)

    print("=== Graph ===")
    print(g)

    g.remove_road("Hospital", "Mall")
    g.remove_location("Park")

    print("=== Graph after removals ===")
    print(g)

    print("Reachable from Hospital (BFS):")
    print(g.bfs_reachable("Hospital"))

    dist, path = g.shortest_path("Hospital", "Mall")
    print("\nShortest path Hospital -> Mall:")
    print("Distance:", dist)
    print("Path:", " -> ".join(path))


if __name__ == "__main__":
    main()