import yaml
import sys
from collections import deque

def solve(yaml_file):
    with open(yaml_file, 'r') as f:
        data = yaml.safe_load(f)
        
    wafers = data.get('wafers', [])
    if not wafers:
        print("No wafers found in input.")
        return

    # Map wafer ID to an index 0..N-1
    id_to_idx = {}
    for idx, w in enumerate(wafers):
        id_to_idx[w['id']] = idx
        
    N = len(wafers)
    initial_pos = [0] * N
    
    # connections[idx] = {'same': [idx_v, ...], 'opp': [idx_u, ...]}
    connections = [{'same': [], 'opp': []} for _ in range(N)]
    
    for idx, w in enumerate(wafers):
        initial_pos[idx] = w['pos']
        for same_id in w.get('same_dir', []):
            if same_id in id_to_idx:
                connections[idx]['same'].append(id_to_idx[same_id])
        for opp_id in w.get('opposite_dir', []):
            if opp_id in id_to_idx:
                connections[idx]['opp'].append(id_to_idx[opp_id])

    start_state = tuple(initial_pos)
    target_state = tuple([0] * N)
    
    if start_state == target_state:
        print("Already at target state!")
        return
        
    # BFS
    queue = deque()
    queue.append((start_state, [])) # state, list of moves
    visited = set()
    visited.add(start_state)
    
    idx_to_id = {idx: w['id'] for idx, w in enumerate(wafers)}
    
    while queue:
        current_state, path = queue.popleft()
        
        # Try all possible moves
        for idx in range(N):
            # We can move wafer idx by +1 or -1
            for direction in [-1, 1]:
                new_pos = list(current_state)
                valid = True
                
                # Apply move to main wafer
                new_pos[idx] += direction
                if new_pos[idx] < -3 or new_pos[idx] > 3:
                    valid = False
                    
                if valid:
                    # Apply move to connected wafers
                    for same_idx in connections[idx]['same']:
                        new_pos[same_idx] += direction
                        if new_pos[same_idx] < -3 or new_pos[same_idx] > 3:
                            valid = False
                            break
                            
                if valid:
                    for opp_idx in connections[idx]['opp']:
                        new_pos[opp_idx] -= direction
                        if new_pos[opp_idx] < -3 or new_pos[opp_idx] > 3:
                            valid = False
                            break
                            
                if valid:
                    new_state = tuple(new_pos)
                    if new_state not in visited:
                        new_path = list(path)
                        new_path.append((idx_to_id[idx], direction))
                        
                        if new_state == target_state:
                            print(f"Found solution in {len(new_path)} moves:")
                            for step, (w_id, d) in enumerate(new_path):
                                d_str = "left" if d == 1 else "right"
                                print(f"Step {step+1}: Move wafer {w_id} {d_str}")
                            return
                            
                        visited.add(new_state)
                        queue.append((new_state, new_path))
                        
    print("No solution found.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python solver.py <input.yaml>")
        sys.exit(1)
    solve(sys.argv[1])
