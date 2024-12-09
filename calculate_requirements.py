from openbabel import pybel

class ChemElement:
    def __init__(self, name, SMILES):
        self.name = name
        self.SMILES = SMILES
    def toString(self):
        return self.name + " " + self.SMILES + "\n"

def process_file(filename):
    chemElems = []
    with open(filename, "r") as file:
        for line in file:
            words = line.strip().split()
            if len(words) > 1:
                chemElems.append(ChemElement(" ".join(words[:-1]), words[-1]))
            elif len(words) == 1:
                chemElems.append(ChemElement("", words[0]))
    return chemElems

def calculateRequirements(moleculeCML):
    requirements = []
    return requirements

chemElems = process_file("zwiazki.txt")
fails = 0
for chEl in chemElems:
    try:
        molecule = pybel.readstring("smi", chEl.SMILES)
        moleculeCML = molecule.write("cml")
        requirements = calculateRequirements(moleculeCML)
        # print(moleculeCML)
    except:
        print("fail: " + chEl.toString())
        fails += 1
        continue
print(fails)
