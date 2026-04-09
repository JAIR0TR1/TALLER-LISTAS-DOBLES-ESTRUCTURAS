"""
doubly_linked_list.py
Doubly Linked List — core data structure for game match history.

Based on: Estructuras de Datos - Listas Dobles (Jhonatan Mideros, 2026)
Each node: anterior ← [ match_data ] → siguiente
Head = cabeza (first match), Tail = cola (last match)
"""

from backend.node import Node


class DoublyLinkedList:
    """
    Doubly Linked List that stores game match history.
    Supports bidirectional traversal (advantage over singly linked lists).
    Allows efficient insert/delete at any position.
    """

    def __init__(self):
        self.head = None      # Cabeza — first match in history
        self.tail = None      # Cola  — last match in history
        self.current = None   # Pointer to the currently viewed match
        self.length = 0       # Total number of nodes

    # ─────────────────────────────────────────────
    # APPEND  →  add node at the END  (cola)
    # ─────────────────────────────────────────────
    def append(self, match: dict) -> None:
        """Insert a new node at the tail of the list."""
        new_node = Node(match)
        if self.head is None:
            # Empty list: head and tail are the same node
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail     # Link backward
            self.tail.next = new_node     # Link forward
            self.tail = new_node          # Update tail
        self.length += 1

    # ─────────────────────────────────────────────
    # PREPEND  →  add node at the START  (cabeza)
    # ─────────────────────────────────────────────
    def prepend(self, match: dict) -> None:
        """Insert a new node at the head of the list."""
        new_node = Node(match)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.next = self.head     # Link forward
            self.head.prev = new_node     # Link backward
            self.head = new_node          # Update head
        self.length += 1

    # ─────────────────────────────────────────────
    # TRAVERSE  →  walk to a specific index
    # ─────────────────────────────────────────────
    def traverse_to_index(self, index: int) -> Node:
        """Walk the list from head and return the node at [index]."""
        current_node = self.head
        i = 0
        while i != index:
            current_node = current_node.next
            i += 1
        return current_node

    # ─────────────────────────────────────────────
    # INSERT  →  add node at specific position
    # ─────────────────────────────────────────────
    def insert(self, index: int, match: dict) -> None:
        """Insert a new node at the specified index."""
        if index == 0:
            self.prepend(match)
        elif index >= self.length:
            self.append(match)
        else:
            new_node = Node(match)
            leader = self.traverse_to_index(index - 1)
            follower = leader.next
            leader.next = new_node
            new_node.prev = leader
            new_node.next = follower
            follower.prev = new_node
            self.length += 1

    # ─────────────────────────────────────────────
    # REMOVE  →  delete node at specific position
    # ─────────────────────────────────────────────
    def remove(self, index: int) -> dict:
        """Remove and return the match at the given index."""
        if self.length == 0:
            return None

        removed = None

        if index == 0:
            removed = self.head.match
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
                self.tail = None
        elif index == self.length - 1:
            removed = self.tail.match
            self.tail = self.tail.prev
            if self.tail:
                self.tail.next = None
            else:
                self.head = None
        else:
            leader = self.traverse_to_index(index - 1)
            node_to_remove = leader.next
            follower = node_to_remove.next
            removed = node_to_remove.match
            leader.next = follower
            follower.prev = leader

        self.length -= 1

        # Reset current if it became invalid
        if self.length == 0:
            self.current = None
        elif self.current is None:
            self.current = self.head

        return removed

    # ─────────────────────────────────────────────
    # NAVIGATE FORWARD  →  use next pointer
    # ─────────────────────────────────────────────
    def go_next(self) -> dict:
        """Move current pointer to the next node (siguiente)."""
        if self.current and self.current.next:
            self.current = self.current.next
            return self.current.match
        return None

    # ─────────────────────────────────────────────
    # NAVIGATE BACKWARD  →  use prev pointer
    # ─────────────────────────────────────────────
    def go_prev(self) -> dict:
        """Move current pointer to the previous node (anterior)."""
        if self.current and self.current.prev:
            self.current = self.current.prev
            return self.current.match
        return None

    # ─────────────────────────────────────────────
    # JUMP  →  set current to specific index
    # ─────────────────────────────────────────────
    def jump_to(self, index: int) -> dict:
        """Set the current pointer to the node at [index]."""
        if 0 <= index < self.length:
            self.current = self.traverse_to_index(index)
            return self.current.match
        return None

    # ─────────────────────────────────────────────
    # GET ALL  →  traverse full list forward
    # ─────────────────────────────────────────────
    def get_all(self) -> list:
        """Traverse from head to tail and return all match records."""
        result = []
        node = self.head
        while node is not None:
            result.append(node.match)
            node = node.next
        return result

    # ─────────────────────────────────────────────
    # SEARCH  →  find match by game name
    # ─────────────────────────────────────────────
    def search_by_game(self, query: str) -> int:
        """Search by game name, return index or -1 if not found."""
        node = self.head
        index = 0
        while node is not None:
            if query.lower() in node.match.get("game", "").lower():
                return index
            node = node.next
            index += 1
        return -1

    # ─────────────────────────────────────────────
    # CURRENT STATE helpers
    # ─────────────────────────────────────────────
    def get_current(self) -> dict:
        return self.current.match if self.current else None

    def get_current_index(self) -> int:
        node = self.head
        index = 0
        while node is not None:
            if node is self.current:
                return index
            node = node.next
            index += 1
        return 0
