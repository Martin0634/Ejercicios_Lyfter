class Node:
    data: str
    next: "Node"
    
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class Stack:
    top: Node
    
    def __init__(self, top=None):
        self.top = top
        self.count_nodes_in_structure = 0
    
    def push(self, new_node):
        if not self.top:
            self.top = new_node
        else:
            current_node = self.top
            self.top = new_node
            new_node.next = current_node
        self.count_nodes_in_structure += 1
    
    def pop(self):
        if not self.top:
            print("No nodes in structure.")
            return
        current_node = self.top
        self.top = current_node.next
        self.count_nodes_in_structure -= 1
        
    def print_structure(self):
        if not self.top:
            print("No nodes in structure.")
        else:
            result = ''
            current_node = self.top
            while current_node is not None:
                if result == '':
                    result += current_node.data
                else:
                    result += ' -> ' + current_node.data
                current_node = current_node.next
            print(f"\t{result}")
    
    def bubble_sort(self):
        if not self.top:
            print("No nodes in structure.")
            return
        swaps = 0
        loop_count = 0
        aux_node = Node('')
        aux_node.next = self.top
        for j in range(self.count_nodes_in_structure - 1):
            prev_node = aux_node
            current_node = aux_node.next
            swap_flag = False
            for i in range(self.count_nodes_in_structure - 1 - j):
                loop_count += 1
                next_node = current_node.next
                if int(current_node.data) < int(next_node.data):
                    swap_flag = True
                    swaps += 1
                    prev_node.next = next_node
                    current_node.next = next_node.next
                    next_node.next = current_node
                    self.top = aux_node.next
                    prev_node = next_node
                else:
                    prev_node = current_node
                    current_node = current_node.next
                self.print_structure()
            if not swap_flag:
                break
            
        print(f"Loops: {loop_count}")
        print(f"Swaps: {swaps}")

class DoubleEndedQueue:
    head: Node
    tail: Node
    
    def __init__(self, head=None, tail=None):
        self.head = head
        self.tail = tail
        self.count_nodes_in_structure = 0
    
    def push_right(self, new_node):
        if not self.head:
            self.head = new_node
            self.tail = new_node
        elif self.tail:
            current_node = self.tail
            current_node.next = new_node
            self.tail = new_node
        self.count_nodes_in_structure += 1
    
    def push_left(self, new_node):
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.count_nodes_in_structure += 1
    
    def pop_right(self):
        if not self.head:
            print("No nodes in structure.")
            return
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            current_node = self.head
            while current_node.next.next is not None:
                current_node = current_node.next
            current_node.next = None
        self.count_nodes_in_structure -= 1
    
    def pop_left(self):
        if not self.head:
            print("No nodes in structure.")
            return
        current_node = self.head
        self.head = current_node.next
        self.count_nodes_in_structure -= 1
    
    def print_structure(self):
        if not self.head:
            print("No nodes in structure.")
            return
        current_node = self.head
        result = ''
        while current_node is not None:
            if current_node == self.head:
                result += str(current_node.data)
            else:
                result += ' -> ' + str(current_node.data)
            current_node = current_node.next
        print(f"\t{result}")
    
    def bubble_sort_queue(self):
        if not self.head:
            print("No nodes in structure.")
            return
        swaps = 0
        loop_count = 0
        aux_node = Node('')
        aux_node.next = self.head
        for k in range(self.count_nodes_in_structure - 1):
            prev_node = aux_node
            current_node = aux_node.next
            swap_flag = False
            for l in range(self.count_nodes_in_structure - 1 - k):
                loop_count += 1
                next_node = current_node.next
                if int(current_node.data) < int(next_node.data):
                    swap_flag = True
                    swaps += 1
                    prev_node.next = next_node
                    current_node.next = next_node.next
                    next_node.next = current_node
                    self.head = aux_node.next
                    prev_node = next_node
                else:
                    prev_node = current_node
                    current_node = current_node.next
                self.print_structure()
            if not swap_flag:
                break
            
        print(f"Loops: {loop_count}")
        print(f"Swaps: {swaps}")
        
class BinaryNode:
    data: str
    left: "Node"
    right: "Node"
    
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

class BinaryTree:
    root: BinaryNode
    
    def __init__(self, root=None):
        self.root = root
    
    def print_tree(self, current):
        if not current:
            return
        print(current.data)
        self.print_tree(current.left)
        self.print_tree(current.right)
    
    def get_inorder_nodes(self, node, nodes):
        if not node:
            return
        self.get_inorder_nodes(node.left, nodes)
        nodes.append(node)
        self.get_inorder_nodes(node.right, nodes)
    
    def bubble_sort(self):
        if not self.root:
            print("No nodes in structure.")
            return
        nodes = []
        self.get_inorder_nodes(self.root, nodes)
        n = len(nodes)
        swaps = 0
        loop_count = 0
        for j in range(n - 1):
            swap_flag = False
            for i in range(n - 1 - j):
                loop_count += 1
                if int(nodes[i].data) > int(nodes[i + 1].data):
                    nodes[i].data, nodes[i + 1].data = nodes[i + 1].data, nodes[i].data
                    swaps += 1
                    swap_flag = True
            if not swap_flag:
                break

        print(f"Loops: {loop_count}")
        print(f"Swaps: {swaps}")


def main ():
    print("Creating Structure")
    node_1 = Node('7')
    node_2 = Node('2')
    node_3 = Node('4')
    node_4 = Node('9')
    node_5 = Node('1')
    node_6 = Node('3')
    node_7 = Node('-11')
    node_8 = Node('6')
    node_9 = Node('-2')
    node_10 = Node('8')
    node_11 = Node('-4')
    node_12 = Node('-3')
    
    my_stack = Stack()
    my_stack.push(node_1)
    my_stack.push(node_2)
    my_stack.push(node_3)
    my_stack.push(node_4)
    my_stack.push(node_5)
    my_stack.push(node_6)
    
    print("\nShowing Stack: ")
    my_stack.print_structure()
    
    print("\nPop Stack: ")
    my_stack.pop()
    
    print("\nShowing Stack: ")
    my_stack.print_structure()
    
    print("\nSorting Stack: ")
    my_stack.bubble_sort()
    
    print("\nShowing Stack: ")
    my_stack.print_structure()
    
    my_deq = DoubleEndedQueue()
    my_deq.push_right(node_7)
    my_deq.push_left(node_8)
    my_deq.push_right(node_9)
    my_deq.push_left(node_10)
    my_deq.push_left(node_11)
    my_deq.push_left(node_12)
    
    print("\nShowing Double Ended Queue: ")
    my_deq.print_structure()
    
    print("\nPop Right Double Ended Queue: ")
    my_deq.pop_right()
    
    print("\nPop Left Double Ended Queue: ")
    my_deq.pop_left()
    
    print("\nSorting Double Ended Queue:")
    my_deq.bubble_sort_queue()
    
    print("\nShowing Double Ended Queue: ")
    my_deq.print_structure()
    
    node_19 = BinaryNode('7')
    node_18 = BinaryNode('6', node_19)
    node_17 = BinaryNode('5')
    node_16 = BinaryNode('4')
    node_14 = BinaryNode('2', node_16, node_17)
    node_15 = BinaryNode('3', node_18)
    
    print("Creating Tree")
    node_13 = BinaryNode('1', node_14, node_15)
    new_binary_tree = BinaryTree(node_13)
    print("\nTree nodes:")
    new_binary_tree.print_tree(node_13)
    
    print("\nSorted Tree:")
    new_binary_tree.bubble_sort()
    
    print("\nBinary Search Tree:")
    new_binary_tree.print_tree(node_13)
if __name__ == '__main__':
    main()