import sys

#reads every non-blank line as a list of names
def read_input(file_name):
    with open(file_name) as source:
        return [line.split() for line in source if line.strip()]

#prints what is wrong and returns False if the input is invalid, returns True if it is valid
def check_input(lines):
    if not lines or len(lines[0]) != 1 or not lines[0][0].isdigit() or int(lines[0][0]) == 0:
        print("Error: the first line must be a single positive integer")
        return False
    n = int(lines[0][0])
    people = lines[1:]
    if len(people) != 2 * n:
        print("Error: there should be", 2 * n, "person lines, but there are", len(people))
        return False

    men = people[:n]
    women = people[n:]
    man_names = {line[0] for line in men}
    woman_names = {line[0] for line in women}
    #a man and a woman can share a name (the supplied files have a man and a woman named Leslie)
    if len(man_names) != n:
        print("Error: two men have the same name")
        return False
    if len(woman_names) != n:
        print("Error: two women have the same name")
        return False

    #a list is valid if it has n names and they are exactly the other group
    for line in men:
        if len(line[1:]) != n or set(line[1:]) != woman_names:
            print("Error:", line[0], "must rank all", n, "women, each once")
            return False
    for line in women:
        if len(line[1:]) != n or set(line[1:]) != man_names:
            print("Error:", line[0], "must rank all", n, "men, each once")
            return False
    return True

#a man keeps his list of women and where he is on it
class Man:
    def __init__(self, name, prefs):
        self.name = name
        self.prefs = prefs          #women's names, best first
        self.next_choice = 0        #index of the next woman he will propose to

    #returns the best woman he hasn't proposed to yet and moves down his list
    def next_woman(self):
        woman = self.prefs[self.next_choice]
        self.next_choice += 1
        return woman

#a woman keeps a ranking of every man and the man she is matched to right now
class Woman:
    def __init__(self, name, prefs):
        self.name = name
        self.rank = {man: position for position, man in enumerate(prefs)}   #man's name -> his position on her list
        self.partner = None

    #True if she likes the new man more than the one she has
    def prefers(self, new_man, current_man):
        return self.rank[new_man.name] < self.rank[current_man.name]

#men propose down their lists, women hold the best man so far and only trade up
#men is a list of Man objects, women is a dictionary of name -> Woman
def gale_shapley(men, women):
    free_men = list(men)    #unmatched men, used as a stack
    while free_men:
        man = free_men.pop()
        woman = women[man.next_woman()]

        if woman.partner is None:               #she is unmatched, so she accepts
            woman.partner = man
        elif woman.prefers(man, woman.partner): #she trades up, her old partner is free again
            free_men.append(woman.partner)
            woman.partner = man
        else:                                   #she rejects him
            free_men.append(man)

#prints the input, checks it, then prints each couple in the order the women appear
def solve(file_name):
    try:
        lines = read_input(file_name)
    except OSError:
        print("Error: could not open", file_name)
        return

    print("Input:")
    for line in lines:
        print(" ".join(line))
    print()

    if not check_input(lines):
        return

    n = int(lines[0][0])
    men = [Man(line[0], line[1:]) for line in lines[1:n + 1]]
    women = {line[0]: Woman(line[0], line[1:]) for line in lines[n + 1:]}
    gale_shapley(men, women)

    #dictionaries keep the order names were added, so this goes in file order
    print("Stable matching:")
    for woman in women.values():
        print(woman.partner.name, woman.name)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Type the input file after the script name, ex: python3 Problem3_StableMatching.py Input_Resources/marraige_ten.txt")
    else:
        solve(sys.argv[1])
