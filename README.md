Data For Part 1
from collections import deque
file_system = {
    "/": ["home", "var", "etc", "tmp", "opt"],
    "home": ["alice", "bob", "sara", "shared"],
    "alice": ["resume.pdf", "notes.txt", "projects"],
    "projects": ["ai_lab4.py", "bfs_dfs.ipynb", "data"],
    "data": ["network.csv", "passwords_backup.txt", "scan_results.json"],
    "bob": ["report.docx", "downloads"],
    "downloads": ["setup.exe", "lecture_video.mp4", "invoice.pdf"],
    "sara": ["thesis_draft.docx", "keylogger_test.py"],
    "shared": ["timetable.xlsx", "policy.pdf", "lab_files"],
    "lab_files": ["lab01.py", "lab02.py", "lab03.py"],
    "var": ["www", "log"],
    "www": ["html", "uploads", "logs"],
    "html": ["index.html", "login.php", "style.css"],
    "uploads": ["photo1.jpg", "shell.php", "brochure.pdf"],
    "logs": ["access.log", "error.log"],
    "log": ["syslog", "auth.log"],
    "etc": ["passwd", "shadow", "hosts", "ssh", "cron.d"],
    "ssh": ["sshd_config", "authorized_keys"],
    "cron.d": ["backup_job", "cleanup_job"],
    "tmp": ["session_a1.tmp", ".hidden_miner"],
    "opt": ["tools"],
    "tools": ["scan.sh", "monitor.py"],     }
file_sizes = {
    "resume.pdf": 220, "notes.txt": 4, "ai_lab4.py": 6, "bfs_dfs.ipynb": 85,
    "network.csv": 340, "passwords_backup.txt": 12, "scan_results.json": 96,
    "report.docx": 150, "setup.exe": 5200, "lecture_video.mp4": 48000,
    "invoice.pdf": 90, "thesis_draft.docx": 1200, "keylogger_test.py": 14,
    "timetable.xlsx": 58, "policy.pdf": 310, "lab01.py": 3, "lab02.py": 4,
    "lab03.py": 5, "index.html": 12, "login.php": 8, "style.css": 15,
    "photo1.jpg": 820, "shell.php": 7, "brochure.pdf": 450,
    "access.log": 15000, "error.log": 800, "syslog": 2200, "auth.log": 640,
    "passwd": 3, "shadow": 2, "hosts": 1, "sshd_config": 4,
    "authorized_keys": 2, "backup_job": 1, "cleanup_job": 1,
    "session_a1.tmp": 1, ".hidden_miner": 3400, "scan.sh": 2, "monitor.py": 9,     }



Tree (Children Name Empty)
tree = dict(file_system)
for children in file_system.values():
    for name in children:
        tree.setdefault(name, [])
DFS ORDER
def dfs_order(graph, start):
    visited = set()
    order = []
    def dfs(node):
        if node in visited:
            return
        visited.add(node)
        order.append(node)
        for child in graph[node]:
            dfs(child)
    dfs(start)
    return order
print("DFS Order:")
print(dfs_order(tree, "/"))                                           
Tree Print
def print_tree(graph, node, depth=0):
    print("    " * depth + node)
    for child in graph[node]:
        print_tree(graph, child, depth + 1)
print("\nTree Structure:")
print_tree(tree, "/") 
Full Paths
def collect_paths(graph, node, current, out):
    if node == "/":
        new_path = "/"
    else:
        new_path = current.rstrip("/") + "/" + node if current != "/" else "/" + node
    out.append((new_path, node))
    for child in graph[node]:
        collect_paths(graph, child, new_path, out)
paths = []
collect_paths(tree, "/", "", paths)
print("\nAll Full Paths:")
for p, _ in paths:
    print(p)

Part B
Suspicious Files 
def is_suspicious(name, size, full_path):
    if name.endswith(".exe"):
        return True
    if name.endswith(".php") and "/uploads/" in full_path:
        return True
    if "password" in name.lower() or "keylogger" in name.lower():
        return True
    if name.startswith(".") and size > 1000:
        return True
    return False
def find_suspicious_dfs(graph, start):
    res = []
    paths = []
    collect_paths(graph, start, "", paths)
    for full, name in paths:
        if name in file_sizes and is_suspicious(name, file_sizes[name], full):
            res.append((full, file_sizes[name]))
    return res
print("\nSuspicious Files (DFS order):")
for full, size in find_suspicious_dfs(tree, "/"):
    print(f"{full}  ({size} KB)")
Folder Sizes and Largest Files
def total_size(node):
    if node in file_sizes:
        return file_sizes[node]
    return sum(total_size(child) for child in tree[node])
print("\nFolder Total Sizes:")
for folder in ["/", "home", "alice", "var", "www", "etc", "tmp", "opt"]:
    print(f"{folder}: {total_size(folder)} KB")
largest = max(file_sizes, key=file_sizes.get)
print(f"\nLargest file: {largest} ({file_sizes[largest]} KB)")
Folders with/ without suspicious 
def has_suspicious(node, full_path=""):
    if node == "/":
        cur = "/"
    else:
        cur = full_path.rstrip("/") + "/" + node if full_path != "/" else "/" + node
    if node in file_sizes and is_suspicious(node, file_sizes[node], cur):
        return True
    for child in tree[node]:
        if has_suspicious(child, cur):
            return True
    return False
all_folders = [n for n in tree if n not in file_sizes]
with_susp = [f for f in all_folders if has_suspicious(f)]
without_susp = [f for f in all_folders if f not in with_susp]
print("\nFolders WITH suspicious files:")
print(with_susp)
print("\nFolders WITHOUT suspicious files:")
print(without_susp)
Part C
BFS Suspicious Order
def bfs_suspicious(graph, start):
    q = deque([(start, "/" if start == "/" else "")])
    res = []
    while q:
        node, cur_path = q.popleft()
        if node == "/":
            full = "/"
        else:
            full = cur_path.rstrip("/") + "/" + node if cur_path != "/" else "/" + node
        if node in file_sizes and is_suspicious(node, file_sizes[node], full):
            res.append((full, file_sizes[node]))
        for child in graph[node]:
            q.append((child, full))
    return res
print("\nSuspicious Files (BFS order):")
for full, size in bfs_suspicious(tree, "/"):
    print(f"{full}  ({size} KB)")
BFS Depth Count 
def bfs_depth_counts(graph, start):
    q = deque([(start, 0)])
    visited = {start}
    counts = {}
    while q:
        node, depth = q.popleft()
        counts[depth] = counts.get(depth, 0) + 1
        for child in graph[node]:
            if child not in visited:
                visited.add(child)
                q.append((child, depth + 1))
    return counts
print("\nBFS Depth Counts:")
for d, c in sorted(bfs_depth_counts(tree, "/").items()):
    print(f"Depth {d}: {c} items")
Part D 
Links and Cycles
tree_links = {k: v.copy() for k, v in tree.items()}
tree_links["alice"].append("shared")
tree_links["shared"].append("www")
tree_links["tmp"].append("home")
order_links = dfs_order(tree_links, "/")
print(f"\nDFS with links + visited set: {len(order_links)} items visited")
def find_path_dfs(graph, start, goal):
    visited = set()
    path = []
    def dfs(node):
        if node in visited:
            return False
        visited.add(node)
        path.append(node)
        if node == goal:
            return True
        for child in graph[node]:
            if dfs(child):
                return True
        path.pop()
        return False
    if dfs(start):
        return path
    return None
def find_path_bfs(graph, start, goal):
    q = deque([(start, [start])])
    visited = {start}
    while q:
        node, path = q.popleft()
        if node == goal:
            return path
        for child in graph[node]:
            if child not in visited:
                visited.add(child)
                q.append((child, path + [child]))
    return None
print("\nDFS path to shell.php (with links):")
print(find_path_dfs(tree_links, "/", "shell.php"))
print("\nBFS path to shell.php (with links):")
print(find_path_bfs(tree_links, "/", "shell.php"))
Task 3
Q1
What data structure does BFS use, and what about DFS? Which single line decides this?
       BFS uses a queue — first in, first out (FIFO). DFS uses a stack — last in, first out (LIFO), or we can use recursion.
The single line that decides everything is how you remove a node.
•	In BFS it's queue.pop(0) or queue.popleft() — takes from the front.
•	In DFS it's stack.pop() — takes from the back.
That one change flips the whole behaviour. The rest of the code is basically the same.
Q2
Why does the DFS code output A C G F B E D and not A B D E C F G? How do you change it?
      Because DFS uses a stack, and the stack pops the last thing you pushed. When we push B and then C, C ends up on top, so it gets popped first. Then C's children F and G get pushed, G is on top, so G comes next. That's why we get A C G F B E D. 
      If you want left-to-right order (A B D E C F G), just push the children in reverse:
stack = stack + graph[node][::-1]
Or in the improved DFS, use reversed (graph[node]) when pushing.
Q3
A graph has 1,000,000 nodes and the goal is only 3 steps away. Which algorithm is better? Which uses less memory on a very deep tree?
If the goal is only 3 steps away, BFS is the better choice. It goes level by level, so it'll hit the goal after just 3 levels. DFS might wander off down some deep branch and waste time. 
But if you have a very deep tree, DFS uses less memory. DFS only stores the current path and sibling. BFS stores the whole frontier— which can blow up your memory on a deep tree.
Q4
Give one situation where BFS can fail (run out of memory) and one where DFS can fail (never finish or give a poor path).
BFS can fail when the branching factor is huge and the goal is deep. The queue just keeps growing until you run out of memory.
DFS can fail if the graph is infinite or has cycles and you don't use a visited set — it'll loop forever.
Point
In a deep tree, DFS might return a really long path that's nowhere near the shortest one.
Q5 
Complete the table for BFS and DFS.
Questions	BFS	DFS 
Data structure	Queue	Stack
Finds the shortest path (unweighted)?	Yes 	No
Complete on a finite graph with a visited set?	Yes	Yes
Time complexity	O(V + E) on graph, O(b^d) on tree	O(V + E) on graph, O(b^m) on tree
Memory use	High: O(V) or O(b^d)	Low on tree: O(b·m); O(V) on graph with visited set
One real-world use from this lab	Network malware spread, shortest hops	Forensic file scan, folder sizes
Q6
Think of your own real-life problem (for example a university campus map, a family tree, a game, a website) and describe it as a graph: what are the nodes, what are the edges, and would you use BFS or DFS? Why?
For my real-life problem, I chose a university campus map. I want to represent the campus as a graph so I can find routes between buildings.
Nodes: The nodes are the important locations on campus — Main Gate, Admin Block, Library, Cafeteria, CS Department, EE Department, Hostel, and Parking.
Edges: The edges are the walking paths that connect these buildings. For example, there is a path from Main Gate to Admin Block, from Admin Block to Library, from Admin Block to Cafeteria, and so on.

          Main Gate
              |
        Admin Block
      /             \
Library             Cafeteria
|                       |
CS Department        EE Department
|                       |
Hostel              Parking

Now, which algorithm would I use? It depends on what I need.
If I want the shortest walking route from Main Gate to Library, I would use BFS. BFS explores level by level, so it guarantees the path with the fewest edges (fewest steps). That is exactly what I need for finding the quickest way.
If I need to explore the entire campus, like checking every building for an event or doing a full security sweep, I would use DFS. DFS goes deep into one path, backtracks, and then explores other branches. It is perfect for covering all nodes without worrying about the shortest path.
So, for shortest route I choose BFS, and for full exploration I choose DFS. Both are useful depending on the goal.

