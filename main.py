import csv
import matplotlib.pyplot as plt

with open("ventes.csv", "r") as f:
    reader = csv.DictReader(f)
    data = list(reader)

total_ca = 0
max_benefice = 0
best_id = None
resultats = []

for row in data:
    prix = float(row["Prix"])
    qte = int(row["Quantite"])
    remise = float(row["Remise"])

    ca_brut = prix * qte
    ca_net = ca_brut * (1 - remise / 100)
    tva = ca_net * 0.2

    total_ca += ca_net

    if ca_net > max_benefice:
        max_benefice = ca_net
        best_id = row["ID"]

    row["CA_Brut"] = ca_brut
    row["CA_Net"] = ca_net
    row["TVA"] = tva

    resultats.append(row)

print("CA Total :", total_ca)
print("Produit le plus rentable :", best_id)

with open("resultats_final.csv", "w", newline="") as f:
    fieldnames = resultats[0].keys()
    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(resultats)

# graphique
ids = [row["ID"] for row in resultats]
ca = [row["CA_Net"] for row in resultats]

plt.bar(ids, ca)
plt.show()