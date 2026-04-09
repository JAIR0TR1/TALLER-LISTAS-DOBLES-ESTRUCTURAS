"""
node.py
Single node of the Doubly Linked List.
Each node stores one game match record and two pointers.
"""


class Node:
    """
    Represents one node in the doubly linked list.
    Structure: [ prev | match_data | next ]
    """

    def __init__(self, match: dict):
        self.match = match   # Data payload: game match dictionary
        self.next = None     # Pointer → next node (siguiente)
        self.prev = None     # Pointer → previous node (anterior)

    def to_dict(self) -> dict:
        """Return the node's data as a plain dictionary."""
        return self.match
