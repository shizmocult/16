class Node:
    def __init__(self, name):
        self.name = name
        self.children = []


class Tree:
    def __init__(self):
        self.root = Node("")

    def add_path(self, path):
        поточний = self.root

        for назва in path.split("\\"):
            знайдений = None

            for дитина in поточний.children:
                if дитина.name == назва:
                    знайдений = дитина
                    break

            if знайдений is None:
                знайдений = Node(назва)
                поточний.children.append(знайдений)

            поточний = знайдений

    def Print(self, вузол=None, рівень=0):
        if вузол is None:
            вузол = self.root

        вузол.children.sort(key=lambda x: x.name)

        for дитина in вузол.children:
            print(" " * рівень + дитина.name)
            self.Print(дитина, рівень + 1)


n = int(input())
дерево = Tree()

for _ in range(n):
    дерево.add_path(input())

дерево.Print()
