path = "put path here"

rows = []
started = False
with open(path) as f:
    for line in f:
        if line.strip().startswith("---"):
            started = True
        elif started:
            try:
                alpha, cl, cd = map(float, line.split()[:3])
                rows.append((alpha, cl, cd))
            except ValueError:
                pass

best_cl = max(rows, key=lambda r: r[1])
print(f"Max CL:      {best_cl[1]:.4f}")
print(f"Stall angle: {best_cl[0]} deg")
print(f"Min CD:      {min(r[2] for r in rows):.5f}")
print(f"Max CL/CD:   {max(r[1] / r[2] for r in rows):.1f}")
