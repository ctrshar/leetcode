class Solution:
    def copyRandomList(self, head):
        copies = {None: None}

        def get_copy(node):
            if node not in copies:
                copies[node] = Node(node.val)
                print(copies[node])
            return copies[node]

        curr = head

        while curr:
            clone = get_copy(curr)
            clone.next = get_copy(curr.next)
            clone.random = get_copy(curr.random)

            curr = curr.next

        return copies[head]
