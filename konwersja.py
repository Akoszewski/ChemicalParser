from openbabel import pybel

# atp = "C1=NC(=C2C(=N1)N(C=N2)[C@H]3[C@@H]([C@@H]([C@H](O3)COP(=O)(O)OP(=O)(O)OP(=O)(O)O)O)O)N"
rybose = "C([C@H]([C@H]([C@H](C=O)O)O)O)O"
smiles = rybose


mol = pybel.readstring("smi", smiles)

cml = mol.write("cml")

with open("rybose.cml", "w") as file:
    file.write(cml)
