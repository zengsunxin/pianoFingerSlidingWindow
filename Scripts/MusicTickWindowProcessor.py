from music21 import converter, note, chord
from collections import defaultdict


#The offset in music21 is in quarter lengths (e.g., 1.0 = one beat in 4/4).
#Setting resolution=4 gives you sixteenth-note resolution (e.g., 0.25 per tick).
#You can adjust the resolution to match your tick definition (e.g., MIDI ticks per quarter note).

class MusicTickWindowProcessor:
    def __init__(self, mxl_path, resolution=4, window_size=5):
        self.mxl_path = mxl_path
        self.resolution = resolution
        self.window_size = window_size
        self.ticks = self.extract_ticks()

    def extract_ticks(self):
        score = converter.parse(self.mxl_path)
        flat_notes = score.flatten().notesAndRests
        tick_map = defaultdict(list)

        for n in flat_notes:
            tick = int(n.offset * self.resolution)
            if isinstance(n, note.Note):
                tick_map[tick].append(n)
            elif isinstance(n, chord.Chord):
                for single_note in n.notes:
                    tick_map[tick].append(single_note)

        max_tick = max(tick_map.keys()) if tick_map else 0
        ticks = []
        for t in range(max_tick + 1):
            ticks.append(tick_map.get(t, []))  # notes at tick t
        return ticks

    def process_windows(self, action):
        for i in range(len(self.ticks) - self.window_size + 1):
            window = self.ticks[i:i + self.window_size]
            action(window, i)


def print_tick_window(window, index):
    print(f"\nWindow {index}:")
    for tick_index, notes in enumerate(window):
        note_names = [n.nameWithOctave for n in notes]
        print(f" Tick {tick_index}: {note_names}")

# Usage:
processor = MusicTickWindowProcessor("test.musicxml", resolution=2, window_size=5)
processor.process_windows(print_tick_window)
