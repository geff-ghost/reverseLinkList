
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


"""
The idea is to reverse the linked list by changing the direction of links using
three pointers: prev, curr, and next. At each step, point the current node to 
its previous node and then move all three pointers forward until the list is
fully reversed.
Time Complexity: O(n)
Space Complexity: O(1)
"""
def reversedList(head):
    curr = head
    prev = None

    # traverse all the nodes of Linked List
    while curr is not None:
        # store next 
        nextNode = curr.next

        # reverse current node's next pointer
        curr.next = prev
        # move pointers one position ahead
        prev = curr
        curr = nextNode
    
    return prev

"""
The idea is to use recursion to reach the last node of the list, which becomes the new head after
reversal. As the recursion starts returning, each node makes its next node point back to itself,
effectively reversing the links one by one until the entire list is reversed.
"""
def reversedList(head):
    if head is None or head.next is None:
        return head
    
    # reverse the rest of linked list and put the first element at the end
    rest = reversedfList

def printList(node):
    while node is not None:
        print(f"{node.value}", end="")
        
        if node.next is not None:
            print(" -> ", end="")
        node = node.next
    print()

if __name__ == "__main__":
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)

    head = reversedList(head)
    printList(head)

