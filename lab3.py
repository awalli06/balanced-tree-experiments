#----------------------Red Black Tree Implementation----------------------

class RBNode:

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        self.colour = "R"

    def get_uncle(self):
        return

    def is_leaf(self):
        return self.left == None and self.right == None

    def is_left_child(self):
        return self == self.parent.left

    def is_right_child(self):
        return not self.is_left_child()

    def is_red(self):
        return self.colour == "R"

    def is_black(self):
        return not self.is_red()

    def make_black(self):
        self.colour = "B"

    def make_red(self):
        self.colour = "R"

    def get_brother(self):
        if self.parent.right == self:
            return self.parent.left
        return self.parent.right

    def get_uncle(self):
        return self.parent.get_brother()

    def uncle_is_black(self):
        if self.get_uncle() == None:
            return True
        return self.get_uncle().is_black()

    def __str__(self):
        return "(" + str(self.value) + "," + self.colour + ")"

    def __repr__(self):
         return "(" + str(self.value) + "," + self.colour + ")"

    #Right rotation around node
    def rotate_right(self):

        # check if left child exists, if not rotation is not possible
        x = self.left
        if x is None:
            return

        # set left child to right child
        self.left = x.right
        # check if right child of left child exists
        # if so we set its parent to current node
        if x.right is not None:
            x.right.parent = self

        # set parent of left child to parent of current node
        x.parent = self.parent

        # check if current node is root, if so we set root to left child
        if self.parent is not None: 
            if self.is_left_child():
                self.parent.left = x
            else:
                self.parent.right = x

        # set right child of left child to current node
        x.right = self
        self.parent = x

    # rotate left similar approach to right rotation but in opposite direction
    def rotate_left(self):
        # check if right child exists, if not rotation is not possible
        y = self.right
        if y is None:
            return

        # set right child to left child
        # check if left child of right child exists if so we set its parent to current node
        self.right = y.left
        if y.left is not None:
            y.left.parent = self

        # set parent of right child to parent of current node
        y.parent = self.parent

        # check if current node is root, if so we set root to right child
        if self.parent is not None:
            if self.is_left_child():
                self.parent.left = y
            else:
                self.parent.right = y

        # set left child of right child to node
        y.left = self
        self.parent = y
        


class RBTree:

    def __init__(self):
        self.root = None

    def is_empty(self):
        return self.root == None

    def get_height(self):
        if self.is_empty():
            return 0
        return self.__get_height(self.root)

    def __get_height(self, node):
        if node == None:
            return 0
        return 1 + max(self.__get_height(node.left), self.__get_height(node.right))

    def insert(self, value):
        if self.is_empty():
            self.root = RBNode(value)
            self.root.make_black()
        else:
            self.__insert(self.root, value)

    def __insert(self, node, value):
        if value < node.value:
            if node.left == None:
                node.left = RBNode(value)
                node.left.parent = node
                self.fix(node.left)
            else:
                self.__insert(node.left, value)
        else:
            if node.right == None:
                node.right = RBNode(value)
                node.right.parent = node
                self.fix(node.right)
            else:
                self.__insert(node.right, value)

    # fix the tree after insertion to maintain red-black properties
    def fix(self, node):
        # we first check if the parent of the node is None if so we make the node black and set it as root
        # this is the case when we insert the first node in the tree or when we insert a node and its parent is the root which is black
        if node.parent is None:
            node.make_black()
            self.root = node
            return

        # here we check if the parent of the node is red if so we need to fix the tree to maintain the properties of the red-black tree
        # we need to check the color of the uncle to see which case
        # here we set parent and grandparent to be used in the while loop to fix the tree
        while node.parent is not None and node.parent.is_red():
            parent = node.parent
            grandparent = parent.parent

            # if the grandparent is None we break the loop because we have reached the root and we have already fixed the tree
            if grandparent is None:
                break

            uncle = node.get_uncle()

            # We have 3 main cases
            # Case 1 - Uncle is red (left or right doesnt matter)
            # Case 2 - Uncle is black (triangle) where the node is a right child and parent is a left child
            # Case 3 - Uncle is black (line) where the node is a left child and parent is a left child

            # Case 1 - Uncle is red
            if uncle is not None and uncle.is_red():
                # change the color of parent, and uncle to black
                parent.make_black()
                uncle.make_black()
                # change the color of grandparent to red
                grandparent.make_red()
                # move the node to the grandparent to check if we need to fix the tree even more
                node = grandparent

            else:
                # here we have 2 cases, if the parent is a left child or a right child
                # this is if the parent is a left child
                if parent == grandparent.left:
                    # Case 2: triangle
                    if node == parent.right:
                        # we rotate left 
                        # set node to parent to see if tree needs more fixing
                        parent.rotate_left()
                        node = parent
                        parent = node.parent
                    # Case 3: line
                    # change the color of parent to black and grandparent to red
                    # rotate right around grandparent
                    parent.make_black()
                    grandparent.make_red()
                    grandparent.rotate_right()
                    # if the grandparent is the root we need to update the root to be the parent
                    if grandparent == self.root:
                        self.root = parent
                # this is if the parent is a right child
                else:
                    # Case 2: triangle
                    if node == parent.left:
                        parent.rotate_right()
                        node = parent
                        parent = node.parent

                    # Case 3: line
                    parent.make_black()
                    grandparent.make_red()
                    grandparent.rotate_left()

                    if grandparent == self.root:
                        self.root = parent
        # after we fix, make sure to check if root is black
        while self.root.parent is not None:
            self.root = self.root.parent

        self.root.make_black()
                    
    def __str__(self):
        if self.is_empty():
            return "[]"
        return "[" + self.__str_helper(self.root) + "]"

    def __str_helper(self, node):
        if node.is_leaf():
            return "[" + str(node) + "]"
        if node.left == None:
            return "[" + str(node) + " -> " + self.__str_helper(node.right) + "]"
        if node.right == None:
            return "[" +  self.__str_helper(node.left) + " <- " + str(node) + "]"
        return "[" + self.__str_helper(node.left) + " <- " + str(node) + " -> " + self.__str_helper(node.right) + "]"

# ---------------------- quick implementation of BST for Experiments 1 & 2 ----------------------------------

# we only need an insert function (to create the BST from a List)
# and get_height function for analysis
import sys
sys.setrecursionlimit(30000)

#BST class Node 
class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

# BST class with insert and get_height functions
class BSTree:
    def __init__(self):
        self.root = None

    # insert function to insert a value in the BST
    def insert(self, value):
        # check if the root is there, if not we create a new node and set it as root
        if self.root is None:
            self.root = BSTNode(value)
            return

        # x is the current node we are at
        x = self.root
        while True:
            # if our value is les than value of the current node
            if value < x.value:
                # if there is no left child we create a new node and set x as its parent and return
                if x.left is None:
                    x.left = BSTNode(value)
                    return
                # if not we move to the left child and continue the loop
                x = x.left
            else:
                # this means our value is greater than or equal to the value of the current node
                # we check if there is a right child and if not we create a new node and set x as its parent and return
                if x.right is None:
                    x.right = BSTNode(value)
                    return
                # if there is a right child we move to the right child and continue the loop
                x = x.right

    #get hieght function for the BST
    def get_height(self):
        return self._get_height(self.root)

    #get height function for a node in BST
    def _get_height(self, node):
        if node is None:
            return 0
        return 1 + max(self._get_height(node.left), self._get_height(node.right))
    
#-------------------------------------    important functions for Experiment 1 and Experiment 2 ----------------------------------
# these are from Lab 1

import random, time
import matplotlib.pyplot as plt

 # Create a random list length "length" containing whole numbers between 0 and max_value inclusive
def create_random_list(length, max_value):
    return [random.randint(0, max_value) for _ in range(length)]


# Creates a near sorted list by creating a random list, sorting it, then doing a random number of swaps
def create_near_sorted_list(length, max_value, swaps):
    L = create_random_list(length, max_value)
    L.sort()
    for _ in range(swaps):
        r1 = random.randint(0, length - 1)
        r2 = random.randint(0, length - 1)
        swap(L, r1, r2)
    return L

def swap(L, i, j):
    L[i], L[j] = L[j], L[i]

#----------------------------------------------------XC3 Trees Implementation---------------------------------------

# We only need to know degree, height and number of nodes
# therefore we can make it very simple

class XC3Tree:
    # init function takes degree as input and creates a tree with that degree
    def __init__(self, degree):
        # here we set the degree of the tree
        self.degree = degree
        # create a list of children of the tree
        self.children = []

        # for each degree we create a child with degree i-2 if i > 2 
        # and degree 0 if i <= 2
        for i in range(1, degree + 1):
            if i > 2:
                child_degree = i - 2
            else:
                child_degree = 0
            # we create a child with degree and add it to the list of children
            self.children.append(XC3Tree(child_degree))

    # get degree function
    def get_degree(self):
        return self.degree

    #get height function
    def get_height(self):
        if self.degree == 0:
            return 1
        return 1 + max(child.get_height() for child in self.children)

    #get number of nodes function
    def get_number_of_nodes(self):
        return 1 + sum(child.get_number_of_nodes() for child in self.children)


#####EXPERIMENT-01#####

def experiment1():
    num_trials = 1000
    list_length = 10000
    max_value = 100000
    
    rbt_heights = []  # stores RBT height from each trial
    bst_heights = []  # stores BST height from each trial
    
    for trial in range(num_trials):
        
        # generating one random list
        data = create_random_list(list_length, max_value)
        
        # inserting the same list into both trees
        rbt = RBTree()
        bst = BSTree()
        for value in data:
            rbt.insert(value)
            bst.insert(value)
            
        # recording both heights    
        rbt_heights.append(rbt.get_height())
        bst_heights.append(bst.get_height())
       
    # computing averages and average difference     
    avg_rbt = sum(rbt_heights) / num_trials
    avg_bst = sum(bst_heights) / num_trials
    
    avg_diff = sum(bst_heights[i] - rbt_heights[i] for i in range(num_trials)) / num_trials
        
    # results
    print("Experiment 1 Results")
    print(f"  Trials       : {num_trials}")
    print(f"  List length  : {list_length}")
    print(f"  Avg RBT height          : {avg_rbt:.2f}")
    print(f"  Avg BST height          : {avg_bst:.2f}")
    print(f"  Avg difference (BST-RBT): {avg_diff:.2f}")
    

# ----------------------------------------- Experiment 2 -----------------------------------------

# In this experiment we compare the height of RBTs and BSTs when built from near-sorted lists
# We start with a fully sorted list and introduce a varying number of random swaps
# The swap values we test are 0 1 2 3 4 5 10 25 50 100 250 500 1000
# For each swap count we run 30 trials and record the average height difference between BST and RBT
# We then plot the number of swaps vs the average height difference and save it as experiment2.png
def experiment2():
    lst_len = 1000
    num_runs = 30
    # the swap values we test, starting from 0 (fully sorted) up to 1000 (nearly random)
    swap_vals = [0, 1, 2, 3, 4, 5, 10, 25, 50, 100, 250, 500, 1000]
    avg_diffs = []

    for swp in swap_vals:
        run_diffs = []
        for _ in range(num_runs):
            # create a near sorted list with swp swaps and insert all values into both trees
            nsl = create_near_sorted_list(lst_len, lst_len * 10, swp)

            rbt = RBTree()
            for val in nsl:
                rbt.insert(val)

            bst = BSTree()
            for val in nsl:
                bst.insert(val)

            # record the height difference between BST and RBT for this run
            run_diffs.append(bst.get_height() - rbt.get_height())

        avg_diffs.append(sum(run_diffs) / num_runs)
        print(f"  swaps={swp:>5}  avg_diff={avg_diffs[-1]:.2f}")

    # plot the results and save the figure
    plt.figure(figsize=(9, 5))
    plt.plot(swap_vals, avg_diffs, 'b-o', linewidth=2, markersize=6)
    plt.xlabel('Number of Swaps')
    plt.ylabel('Average Height Difference (BST - RBT)')
    plt.title('Experiment 2: Number of Swaps vs Average Height Difference')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('experiment2.png', dpi=150)
    plt.close()
    print("  Figure saved as experiment2.png")

    return swap_vals, avg_diffs


#---------------------------------EXPERIMENT-03----------------------------

import math

def experiment3():
    
    # building trees for degrees 0 - 25 and record heights.
    results = []
    
    for i in range(26):
        tree = XC3Tree(i)
        height = tree.get_height()
        results.append((i, height))
        
    
    # printing the degree v/s height table

    print("Experiment 3: Degree v/s Height")
    print(f" {'Degree':>6} | {'Height':>6}")
    
    for degree, height in results:
        print(f" {degree:>6} | {height:>6}")
    

        
#--------------------- Experiment 4 ---------


# We have to create XC3 trees for degrees 0 to 25
# Count nodes for each tree
# We will do this with a simple print statement to show the resutls
# We will also calculate height for each tree for section 4.2

def experiment_4():
    print ("Degree | Nodes | Height")

    # results list
    x = []

    # loop through degrees from 0 to 25
    for i in range(26):
        # create a tree with degree i
        # calculate number of nodes and height using respective methods
        t = XC3Tree(i)
        nodes = t.get_number_of_nodes()
        height = t.get_height()
        # append the results to the list of results
        x.append((i, nodes, height))
        # print the results
        print (f"{i:6} | {nodes:5} | {height:6}")
    return

#experiment 4.2 to see the logorithmic relationship between number of nodes and height in XC3 trees, copy paste of experiment 4.1.

def experiment_4_2():
    degrees = []
    nodes_list = []
    heights_list = []

    for i in range(26):
        t = XC3Tree(i)
        n = t.get_number_of_nodes()
        h = t.get_height()

        degrees.append(i)
        nodes_list.append(n)
        heights_list.append(h)

    plt.figure(figsize=(8,5))
    plt.plot(nodes_list, heights_list, 'bo-', linewidth=2)

    plt.xlabel("Number of Nodes")
    plt.ylabel("Height")
    plt.title("Experiment 4.2 — Height vs Nodes in XC3 Trees")

    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("experiment4_2.png", dpi=150)
    plt.close()

#experiment1()
#experiment2()
#experiment3()
#experiment_4()
#experiment_4_2()
