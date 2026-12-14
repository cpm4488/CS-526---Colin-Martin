import sys

#follows the parents up to the leader and points everything it passed at the leader
def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]

#returns False if a and b already have the same leader (that trail would make a cycle)
def union(parent, sz, a, b):
    ra = find(parent, a)
    rb = find(parent, b)
    if ra == rb:
        return False
    #the smaller group goes under the bigger one
    if sz[ra] < sz[rb]:
        temp = ra
        ra = rb
        rb = temp
    parent[rb] = ra
    sz[ra] = sz[ra] + sz[rb]
    return True

def get_cost(trail):
    return trail[2]

def main():
    lines = []
    for line in sys.stdin:
        if line.strip() != "":
            lines.append(line.split())

    sites = lines[0]
    trails = []
    for line in lines[1:]:
        trails.append((line[0], line[1], int(line[2])))

    parent = {}
    sz = {}
    for s in sites:
        parent[s] = s
        sz[s] = 1
    #if a trail has a site that wasnt on the first line it still needs to be added
    for trail in trails:
        for s in [trail[0], trail[1]]:
            if s not in parent:
                parent[s] = s
                sz[s] = 1

    #sort() is stable so trails with the same cost stay in input order
    trails.sort(key=get_cost)

    needed = len(parent) - 1
    chosen = []
    total = 0
    for trail in trails:
        if len(chosen) == needed:
            break
        if union(parent, sz, trail[0], trail[1]):
            chosen.append(trail)
            total = total + trail[2]

    if len(chosen) < needed:
        print("Cannot connect all sites")
        return

    print("Trails to pave:")
    for trail in chosen:
        print("  " + trail[0] + " " + trail[1] + " " + str(trail[2]))
    print("Total cost:", total)

if __name__ == "__main__":
    main()
