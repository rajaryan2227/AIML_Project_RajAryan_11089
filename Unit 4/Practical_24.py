# Alpha-Beta Pruning on a game tree, compared with plain Min-Max
# Tree from the lecture: A (MAX) -> B, C (MIN) -> D, E, F, G (MAX) -> leaves
INF = float('inf')
tree = {
    "A": ["B", "C"],
    "B": ["D", "E"], "C": ["F", "G"],
    "D": [3, 5], "E": [6, 9], "F": [1, 2], "G": [0, 7],
}
maximising = {"A": True, "B": False, "C": False, "D": True, "E": True, "F": True, "G": True}
 
leaves_plain = []
leaves_ab = []
 
def minimax(node):
    if isinstance(node, int):
        leaves_plain.append(node)
        return node
    values = [minimax(c) for c in tree[node]]
    return max(values) if maximising[node] else min(values)
 
def alphabeta(node, alpha, beta):
    if isinstance(node, int):
        leaves_ab.append(node)
        return node
    if maximising[node]:
        value = -INF
        for child in tree[node]:
            value = max(value, alphabeta(child, alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                print(f"  Prune at {node}: alpha = {alpha} >= beta = {beta}")
                break
        return value
    else:
        value = INF
        for child in tree[node]:
            value = min(value, alphabeta(child, alpha, beta))
            beta = min(beta, value)
            if alpha >= beta:
                print(f"  Prune at {node}: alpha = {alpha} >= beta = {beta}")
                break
        return value
 
print("Plain Min-Max")
mm = minimax("A")
print("  Root value:", mm, "  Leaves examined:", leaves_plain, f"({len(leaves_plain)} leaves)")
 
print("\nAlpha-Beta Pruning")
ab = alphabeta("A", -INF, INF)
print("  Root value:", ab, "  Leaves examined:", leaves_ab, f"({len(leaves_ab)} leaves)")
print("\nSame answer:", mm == ab)

