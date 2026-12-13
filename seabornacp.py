import matplotlib.pyplot as plt
import seaborn as sns

missions = [
    "Kepler", "Kepler", "Kepler", "Kepler", "Kepler", "Kepler",
    "TESS", "TESS", "TESS", "TESS", "TESS", "TESS",
    "JWST", "JWST", "JWST", "JWST",
    "Harps", "Harps", "Harps", "Harps",
]

orbital_period_days = [
    11.1, 24.6, 88.4, 130.7, 289.5, 384.2,
    3.2, 6.8, 14.5, 29.1, 48.0, 92.4,
    180.0, 420.0, 950.0, 1600.0,
    4.1, 15.8, 62.3, 210.4,
]

distance_ly = [
    120, 240, 310, 450, 580, 720,
    35, 58, 92, 140, 195, 260,
    42, 85, 130, 210,
    19, 38, 74, 115,
]

sns.barplot(x=missions,y=distance_ly,color="steelblue")
plt.title("Mean distance by mission")
plt.xlabel("Missions")
plt.ylabel("Distance")
plt.show()

sns.histplot(x=missions,y=orbital_period_days,bins=6)
plt.title("Orbital Period Vs Distance")
plt.xlabel("Orbital period")
plt.ylabel("Distance")
plt.tight_layout()
plt.show()

sns.kdeplot(x=orbital_period_days,y=distance_ly,fill=True)
plt.title("Orbital period vs distance")
plt.xlabel("Orbital period")
plt.ylabel("Distance")
plt.show()