class Node:
  def __init__(self, data, next=None):
    self.data = data
    self.next = next

def addTwoNumbers(l1, l2):
  curr1 = l1
  curr2 = l2
  carry = 0
  head = Node(0)
  tail = head
  while curr1 and curr2:
    total = curr1.data + curr2.data + carry
    node = Node(total%10)
    tail.next = node
    tail = tail.next
    carry = total//10
    curr1 = curr1.next
    curr2 = curr2.next
    
  while curr1:
    total = curr1.data + carry
    node = Node(total%10)
    tail.next = node
    tail = tail.next
    carry = total//10
    curr1 = curr1.next

  while curr2:
    total = curr2.data + carry
    node = Node(total%10)
    tail.next = node
    tail = tail.next
    carry = total//10
    curr2 = curr2.next

  if carry:
    node = Node(carry)
    tail.next = node
    tail = tail.next
    
  return head.next

class SLL:
  def __init__(self):
    self.head = None
    self.tail = None
    
  def insert(self, data):
    node = Node(data)
    if self.head is None:
      self.head = node
    else:
      self.tail.next = node
    self.tail = node

#MORE PRESICE CODE
def addTwoNumbers(l1, l2):
  curr1 = l1
  curr2 = l2
  carry = 0
  head = Node(0)
  tail = head
  while curr1 or curr2 or carry:
    total = (curr1.data if curr1 else 0) + (curr2.data if curr2 else 0) + carry
    node = Node(total%10)
    tail.next = node
    tail = tail.next
    curr1 = curr1.next if curr1 else None
    curr2 = curr2.next if curr2 else None
    carry = total//10
  return head.next

