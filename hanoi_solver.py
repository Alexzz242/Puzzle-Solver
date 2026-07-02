import argparse


def solve_hanoi(n, source='Tower A', target='Tower C', auxiliary='Tower B'):
    return [] if n == 0 else (
        solve_hanoi(n - 1, source, auxiliary, target)
        + [(source, target)]
        + solve_hanoi(n - 1, auxiliary, target, source)
    )


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Tower Hanoi alg')
    parser.add_argument('disks', nargs='?', type=int, default=5, help='Number of disks')
    parser.add_argument('--source', default='Tower A', help='Source pole label')
    parser.add_argument('--target', default='Tower C', help='Target pole label')
    parser.add_argument('--aux', default='Tower B', help='Auxiliary pole label')
    args = parser.parse_args()

    moves = solve_hanoi(args.disks, args.source, args.target, args.aux)
    print(f'Solve Tower of Hanoi with {args.disks} disks in {len(moves)} moves:')
    for i, (src, dst) in enumerate(moves, 1):
        print(f'{i}. Move disk from {src} to {dst}')
