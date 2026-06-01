class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def print_list(self):
        current = self.head
        values = []

        while current:
            values.append(str(current.data))
            current = current.next

        print(" -> ".join(values))

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def sort(self):
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head):
        if head is None or head.next is None:
            return head

        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left = self._merge_sort(head)
        right = self._merge_sort(next_to_middle)

        return self._merge_sorted_nodes(left, right)

    def _get_middle(self, head):
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    @staticmethod
    def _merge_sorted_nodes(left, right):
        dummy = Node()
        current = dummy

        while left and right:
            if left.data <= right.data:
                current.next = left
                left = left.next
            else:
                current.next = right
                right = right.next

            current = current.next

        if left:
            current.next = left

        if right:
            current.next = right

        return dummy.next


def merge_two_sorted_lists(list1, list2):
    merged_list = LinkedList()
    merged_list.head = LinkedList._merge_sorted_nodes(list1.head, list2.head)
    return merged_list


if __name__ == "__main__":
    linked_list = LinkedList()

    for value in [7, 3, 9, 1, 5]:
        linked_list.insert_at_end(value)

    print("Початковий список:")
    linked_list.print_list()

    linked_list.reverse()
    print("Реверсований список:")
    linked_list.print_list()

    linked_list.sort()
    print("Відсортований список:")
    linked_list.print_list()

    list1 = LinkedList()
    list2 = LinkedList()

    for value in [1, 4, 7]:
        list1.insert_at_end(value)

    for value in [2, 3, 8]:
        list2.insert_at_end(value)

    merged = merge_two_sorted_lists(list1, list2)

    print("Об'єднаний відсортований список:")
    merged.print_list()