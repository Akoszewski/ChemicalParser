from molecules import Molecule

class ChemElement:
    def __init__(self, name, SMILES):
        self.name = name
        self.SMILES = SMILES
    def toString(self):
        return self.name + " " + self.SMILES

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

def main():
    chemElems = process_file("zwiazki.txt")
    molecules = []
    for chEl in chemElems:
        print(f"Processing {chEl.name}...")
        molecule = Molecule(chEl.name, chEl.SMILES)
        molecules.append(molecule)

    with open("molecules.txt", "w") as f:
        for molecule in molecules:
            f.write(molecule.toString())

    with open("cmls.xml", "w") as f:
        for molecule in molecules:
            f.write(molecule.toStringAsCml())

main()
