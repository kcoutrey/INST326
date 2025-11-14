POSITIONS = {
    "A" :  0,
    "A#":  1,
    "Bb":  1,
    "B" :  2,
    "C" :  3,
    "C#":  4,
    "Db":  4,
    "D" :  5,
    "D#":  6,
    "Eb":  6,
    "E" :  7,
    "F" :  8,
    "F#":  9,
    "Gb":  9,
    "G" : 10,
    "G#": 11,
    "Ab": 11
}

PITCHES = {
    0:  ["A"],
    1:  ["A#", "Bb"],
    2:  ["B"],
    3:  ["C"],
    4:  ["C#", "Db"],
    5:  ["D"],
    6:  ["D#", "Eb"],
    7:  ["E"],
    8:  ["F"],
    9:  ["F#", "Gb"],
    10: ["G"],
    11: ["G#", "Ab"]
}


class Note:
    """Creates a simulation of the 12 step-musical chromatic scale.
    Each note has a position from 0-11, alongside a perspective of 
    # (sharp), b (flat), or None, indicating the musical pitch.
    
    Attributes:
        position(int): The specific position of the note in the chromatic 
        scale
        perspectice (str): The perspective of the Note in context of its pitch
        (#, b, None)
    """
def __init__(self, position, perspective=None):
    if isinstance(position, str):
        self.position = POSITIONS[position]
        if not perspective and len(position) == 2:
            self.perspective = position[1]
        else:
            self.perspective = perspective
    else:
        self.position = position
        self.perspective = perspective

def __invert__(self):
    if self.perspective is None:
        next_perspective = None
    elif self.perspective == '#':
        next_perspective = 'b'
    elif self.perspective == 'b':
        next_perspective == '#'
    else:
        next_perspective = self.perspective
        
    return Note(self.position, next_perspective)

def __addition__(self, steps):
    next_position = (self.position + steps) % 12
    return Note(next_position, self.persepctive)

def __subtraction__(self, steps):
    next_position = (self.position - steps) % 12
    return Note(next_position, self.persepctive)

def __rightshift__(self, s):
    return (self.position - s.position) % 12

def __leftshift__(self, s):
    return (self.position + s.position) % 12