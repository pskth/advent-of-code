def count_beam_splits(diagram):
    lines = diagram.strip().split('\n')
    grid = [list(line) for line in lines]
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    # Find starting position
    start_col = -1
    for c in range(cols):
        if grid[0][c] == 'S':
            start_col = c
            break
    
    if start_col == -1:
        return 0
    
    active_beams = [(0, start_col)]
    split_count = 0
    processed = set()
    
    while active_beams:
        new_beams = []
        
        for row, col in active_beams:
            next_row = row + 1
            
            if next_row >= rows:
                continue
            
            if grid[next_row][col] == '^':
                if (next_row, col) not in processed:
                    split_count += 1
                    processed.add((next_row, col))
                    
                    left_col = col - 1
                    right_col = col + 1
                    
                    if left_col >= 0:
                        new_beams.append((next_row, left_col))
                    if right_col < cols:
                        new_beams.append((next_row, right_col))
            else:
                new_beams.append((next_row, col))
        
        active_beams = new_beams
    
    return split_count


example = """
.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............
"""

result = count_beam_splits(example)
print(f"Example: {result} splits (expected 21)")

with open('./d7/d7_input.txt', 'r') as f:
    puzzle_input = f.read()

result = count_beam_splits(puzzle_input)
print(f"Answer: {result} splits")