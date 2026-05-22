class SinglyLinkedListNode:

    def __init__(self, data):

        self.data = data
        self.next = None


def insertNodeAtTail(head, data):

    newNode = SinglyLinkedListNode(data)
    if head is None:
        head = newNode
        return head
    temp = head
    # move till last node
    while temp.next is not None:

        temp = temp.next

    # insert at tail
    temp.next = newNode

    return head

# insertion sort algo 
# linkedlist smjha usse pehle aaj list aur dictionary aur tupleeand recursion
