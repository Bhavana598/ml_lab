from scipy.spatial import distance

p1 = (1, 1)
p2 = (4, 5)

d = distance.euclidean(p1, p2)

print("Shortest distance =", d)