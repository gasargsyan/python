from enum import Enum
from dataclasses import dataclass
from typing import Dict, List
import time
import random

"""
TURING MACHINE - It's an abstract mathematical model of computation. In theory, Turing Machine can compute everything computable. 

The original machine consists of 3 parts.
1) An infinite tape containing any possible symbols. It's like an infinite list.
2) A pointer, pointing to a single symbol on the tape at a time. It's like an index inside the list.
3) A set of states. In a single moment the machine can be only in a single state. It's like a global variable.

The states, pointer and tape are dynamically modified during the *execution*.

Before execution, we must give the machine an input - the initial tape, the initial state, the initial pointer and the code to run.

At each *step*, the machine executes an instruction of the form

If in a state X and points to a symbol S0:
    enter the state Y
    write the symbol S1 in place of S0
    move the pointer (either left, right or stay in place).

It's written in a tuple of the form (from_state, to_state, read, write, move)

It continues this way until the HALT state is reached.

In our case you will work with a *deterministic*, *clockwise* Turing Machine.
    deterministic - for any state and tape symbol there's only a SINGLE possible instruction. i.e. No ambiguity
    clockwise - because we can't have an infinite tape (except a lazy one) the pointer will loop around at the boundaries.

Your task is to implement the missing code and run an example of a correctly working Turing Machine.

As a bonus, you should solve the Halting Problem, i.e. determine if the code contains loops.
Note: You might know that this problem is considered unsolvable for the general Turing Machine, but in our case as we have a finite tape, the problem can be easily solved. If you happen to have a spare time, optimize the loop detection to use as less space as possible.

Good luck.
"""

class Move(Enum):
    LEFT = -1
    RIGHT = 1
    STAY = 0


class Symbol(Enum):
    ZERO = 0
    ONE = 1


class StateType(Enum):
    ORDINARY = 0
    HALT = 1


@dataclass(frozen=True)
class State:
    """ 
        State is just a way to react to the same symbol differently. A state q0 at 0 can write 1 and go left, state q1 at 0 can write 1 and go right and so on. State can have any name. It can be either an ordinary state or a halt state. Reaching halt state stops the machine.
    """
    name: str
    type: StateType = StateType.ORDINARY

    def __repr__(self) -> str:
        return self.name


@dataclass(frozen=True)
class Transition:
    """ 
        Transition depends on the current state (which is inside the machine) and the current symbol read by the pointer. 
        Notation is read/write -> state (move). e.g. 0/1 -> q1 (left)
    """
    read: Symbol
    write: Symbol
    move: Move
    to_state: State

    def __repr__(self) -> str:
        return f"{self.read.value}/{self.write.value} -> {self.to_state} ({self.move.name})"


class Tape:
    """ 
        The tape is basically a list of Symbols with a pointer.
        The pointer loops at the boundaries, as if the tape was circular.
    """

    def __init__(self, symbols: List[Symbol], pointer: int = 0):
        self.symbols = symbols
        self.pointer = pointer % len(symbols)

    @classmethod
    def from_values(cls, values: List[int], pointer: int = 0):
        return cls([Symbol(v) for v in values], pointer)

    @classmethod
    def random_tape(cls, length:int):
        return cls([random.choice(list(Symbol)) for _ in range(length)], random.randint(0,length-1))

    def current(self) -> Symbol:
        return self.symbols[self.pointer % len(self.symbols)]

    def execute(self, write: Symbol, move: Move):
        """ Executing the tape instruction is writing into the tape and moving the pointer. It should be O(1) complexity. """
        
        ...

    def draw(self):
        """ Visualize the tape as a straight line of symbols. Ideally, show where's the pointer at the current moment """
        ...


class Code:
    def __init__(self):
        # transitions[state][symbol] -> Transition
        self.transitions: Dict[State, Dict[Symbol, Transition]] = {}
        self.states: Dict[str, State] = {}

    def set_transition(
        self,
        from_state: State,
        to_state: State,
        read: Symbol,
        write: Symbol,
        move: Move,
    ):
        """ it's a shorthand to easily create a new transition for a particular state and symbol """
        self.transitions.setdefault(from_state, {}) # setdefault returns the value for a specified key if the key exists. Otherwise inserts the key with a given default value

        self.transitions[from_state][read] = Transition(
            read=read,
            write=write,
            move=move,
            to_state=to_state,
        )
    

    def generate_states(self, names: List[str]):
        """ Take a list of names (strings) and populate the set of states in the code. The last state will be the halt state """
        ...


class TuringMachine:
    def __init__(self, tape: Tape, code: Code, initial_state: State):
        self.tape = tape
        self.code = code
        self.current_state = initial_state

    def run(self, max_steps: int = 10_000):
        """
            Draws the tape and executes a single step at a time. Reaching a halt state breaks the loop. For the debugging purposes, the looping is prevented during the execution.
        """
        for _ in range(max_steps):
            self.tape.draw()
            if self.current_state.type == StateType.HALT:
                return
            self.step()

        raise RuntimeError("Machine did not halt (possible infinite loop)")
    
    def step(self):
        """ Perform the transition based on the current state and pointer. You should use both the Code (set of all states and transitions) and the Tape (current pointer). """

        # note: implement error handling if the current state has no transition to perform for the specific symbol. e.g. if there's no instruction for state q0 on 0, raise an exception.
        ...

    def snapshot(self):
        """ Snapshots the machine's current configuration — enough information to resume execution exactly from this point. """
        ...

    def detect_loop(self):
        """ 
            The easiest way to solve this is to keep the set of already seen configurations and check if it happens twice. Explain why it works. 
            
            If it happens that you're familiar with Turing machines or graphs or cycle detections, here are three additional exercises.
            1) Optimize the algorithm. Use the *measure_time* function to show that it works faster for a randomly generated tape of length 5000.
            2) Solve the same problem without using the *snapshot* function. Hint: Use two pointers method.
            3) Explain why as the tape grows larger the problem becomes theoretically unsolvable.
        """
        ...

def measure_time(func):
    now = time.time()

    func()

    end = time.time()
    print("Time measured: ", end-now)

# write a simple Turing machine example. Note that even the most trivial programs (binary addition) can be quite difficult to make. So the example doesn't really have to be meaningful. Try to deliberately cause loops and detect them.