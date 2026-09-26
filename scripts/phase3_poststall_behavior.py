import matplotlib.pyplot as plt

# open the xfoil polar file
filename = "/Users/kyle/Desktop/AeroEngineering_Material/Phase 3/filenamehere"
f = open(filename, "r")
lines = f.readlines()
f.close()

alpha = []
CL = []
CD = []

# find where the actual numbers start (skip the header stuff)
start = 0
for i in range(len(lines)):
    if "alpha" in lines[i]:
        start = i + 3  # header line + dashes + blank line usually
        break

for line in lines[start:]:
    line = line.strip()
    if line == "":
        continue
    vals = line.split()
    if len(vals) < 3:
        continue
    a = float(vals[0])
    cl = float(vals[1])
    cd = float(vals[2])
    alpha.append(a)
    CL.append(cl)
    CD.append(cd)

# now plot CL and CD vs alpha on same graph with two y axes
fig, ax1 = plt.subplots()

ax1.plot(alpha, CL, 'b-o', markersize=3, label="CL")
ax1.set_xlabel("Alpha (deg)")
ax1.set_ylabel("CL", color='b')

ax2 = ax1.twinx()
ax2.plot(alpha, CD, 'r-s', markersize=3, label="CD")
ax2.set_ylabel("CD", color='r')

plt.title("airfoilhere - CL and CD vs Alpha (Re = 100,000)")
fig.tight_layout()
plt.savefig("/Users/kyle/Desktop/AeroEngineering_Material/Phase 3/filenameofsavedfile.png")
plt.show()
