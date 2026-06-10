from structures.normal_queue import NormalQueue
from structures.priority_queue import PriorityQueue
from structures.stack import Stack


def test_fila_comum_fifo() -> None:
    queue = NormalQueue()
    queue.enqueue("primeiro")
    queue.enqueue("segundo")

    assert queue.dequeue() == "primeiro"
    assert queue.dequeue() == "segundo"
    assert queue.dequeue() is None


def test_fila_prioridade_fifo_entre_prioritarios() -> None:
    queue = PriorityQueue()
    queue.enqueue("prioritario-1")
    queue.enqueue("prioritario-2")

    assert queue.dequeue() == "prioritario-1"
    assert queue.dequeue() == "prioritario-2"


def test_pilha_desfaz_ultimo() -> None:
    stack = Stack()
    stack.push("a")
    stack.push("b")

    assert stack.pop() == "b"
    assert stack.pop() == "a"
    assert stack.pop() is None
