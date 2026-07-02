import argparse
from collections import deque


def solve_kangaroo_bridge(left_count=3, right_count=3):
    start = 'L' * left_count + '_' + 'R' * right_count
    goal = 'R' * right_count + '_' + 'L' * left_count

    def get_neighbors(state):
        empty = state.index('_')
        neighbors = []

        for offset in (-1, 1, -2, 2):
            source = empty + offset
            if not (0 <= source < len(state)):
                continue

            animal = state[source]
            if animal == '_':
                continue

            if offset == -1 and animal != 'L':
                continue
            if offset == 1 and animal != 'R':
                continue

            if abs(offset) == 2:
                middle = (empty + source) // 2
                if animal == 'L' and state[middle] != 'R':
                    continue
                if animal == 'R' and state[middle] != 'L':
                    continue

            new_state = list(state)
            new_state[empty], new_state[source] = new_state[source], '_'
            move_type = 'Jump' if abs(offset) == 2 else 'Move'
            move = f"{move_type} {animal} from {source} to {empty}"
            neighbors.append((''.join(new_state), move))

        return neighbors

    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path

        for next_state, move in get_neighbors(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [move]))

    return None


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Solve the kangaroo bridge puzzle.')
    parser.add_argument('left', nargs='?', type=int, default=2, help='Number of kangaroos on the left side')
    parser.add_argument('right', nargs='?', type=int, default=2, help='Number of kangaroos on the right side')
    args = parser.parse_args()

    moves = solve_kangaroo_bridge(args.left, args.right)
    if not moves:
        print('No solution found.')
    else:
        print(f'Found solution for left={args.left}, right={args.right} in {len(moves)} moves:')
        for i, move in enumerate(moves, 1):
            print(f'{i}. {move}')