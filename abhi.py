MOD = 10**9 + 7

from collections import defaultdict

def add_basis(basis, x):
    # Insert x into linear basis (not necessarily reduced)
    for b in basis:
        x = min(x, x ^ b)
    if x:
        basis.append(x)

def reduce_basis(basis):
    # Gaussian elimination to row-echelon form (MSB-first) and record pivot bits
    B = basis[:]
    i = 0
    for bit in range(60, -1, -1):
        pivot = -1
        for j in range(i, len(B)):
            if (B[j] >> bit) & 1:
                pivot = j
                break
        if pivot == -1:
            continue
        B[i], B[pivot] = B[pivot], B[i]
        for j in range(len(B)):
            if j != i and ((B[j] >> bit) & 1):
                B[j] ^= B[i]
        i += 1
    return B[:i]

def solve():
    import sys
    sys.setrecursionlimit(300000)
    input = sys.stdin.readline

    n, m = map(int, input().split())
    g = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v, t = map(int, input().split())
        g[u].append((v, t))
        g[v].append((u, t))

    visited = [False] * (n + 1)
    xor_to_root = [0] * (n + 1)
    ans = 0

    def dfs(u, parent, comp_nodes, basis):
        visited[u] = True
        comp_nodes.append(u)
        for v, w in g[u]:
            if not visited[v]:
                xor_to_root[v] = xor_to_root[u] ^ w
                dfs(v, u, comp_nodes, basis)
            elif v != parent:
                # non-tree edge forms a cycle
                cycle_xor = xor_to_root[u] ^ xor_to_root[v] ^ w
                add_basis(basis, cycle_xor)

    pow2 = [1] * 70
    for i in range(1, 70):
        pow2[i] = (pow2[i - 1] * 2) % MOD

    for i in range(1, n + 1):
        if not visited[i]:
            comp_nodes = []
            basis = []
            dfs(i, -1, comp_nodes, basis)
            red_basis = reduce_basis(basis)
            k = len(red_basis)

            togglable = [False] * 61
            for vec in red_basis:
                x = vec
                bpos = 0
                while x:
                    if x & 1:
                        togglable[bpos] = True
                    x >>= 1
                    bpos += 1

            size = len(comp_nodes)

            pairs = size * (size - 1) // 2 % MOD
            for b in range(61):  # consider bits 0..60 (since ti ≤ 1e18)
                cnt1 = 0
                for u in comp_nodes:
                    cnt1 += (xor_to_root[u] >> b) & 1
                cnt0 = size - cnt1
                bit_val = pow2[b]

                if togglable[b]:
                    # This bit can be toggled by the cycle space: half of 2^k values have bit=1
                    contrib = pairs * (pow2[k - 1] if k > 0 else 0) % MOD
                    contrib = contrib * bit_val % MOD
                else:
                    # Bit fixed by base path; multiply by all combinations of other cycle bits
                    contrib = (cnt1 * cnt0) % MOD
                    contrib = contrib * pow2[k] % MOD
                    contrib = contrib * bit_val % MOD

                ans = (ans + contrib) % MOD

    print(ans % MOD)

if __name__ == "__main__":
    solve()