from openbabel import pybel
import xml.etree.ElementTree as ET
from collections import defaultdict

class ChemElement:
    def __init__(self, name, SMILES):
        self.name = name
        self.SMILES = SMILES
    def toString(self):
        return self.name + " " + self.SMILES + "\n"

class Atom:
    def __init__(self, id, type, hydrogen_count):
        self.id = id
        self.type = type
        self.bonds1 = hydrogen_count
        self.bonds2 = 0
        self.bonds3 = 0
        
    def toString(self):
        return f"{self.type}({self.bonds1}, {self.bonds2}, {self.bonds3})"

    def equals(self, other):
        return self.type == other.type and \
            self.bonds1 == other.bonds1 and \
            self.bonds2 == other.bonds2 and \
            self.bonds3 == other.bonds3

class Molecule:
    def __init__(self, name, cml):
        self.name = name
        self.CML = cml
        self.atoms = {}
        self.hydrogenCount = 0
        self.bonds_1 = 0
        self.bonds_2 = 0
        self.bonds_3 = 0

    def Print(self):
        atom_count_map = {}
        for atom in self.atoms.values():
            atom_count_map[atom.toString()] = 0
        for atom in self.atoms.values():
            atom_count_map[atom.toString()] += 1
        for key, value in atom_count_map.items():
            print(f"{value} x {key}")
        print(f"Wiazania pojedyncze: {self.bonds_1}")
        print(f"Wiazania podwojne: {self.bonds_2}")
        print(f"Wiazania potrojne: {self.bonds_3}")
        print("")
    
    def toStringAsCml(self):
        return f"{self.name}\n{self.CML}\n"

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

def parseMolecule(name, moleculeCML):
    root = ET.fromstring(moleculeCML)
    ns = {'cml': "http://www.xml-cml.org/schema"}

    molecule = Molecule(name, moleculeCML)
    atom_elements = root.find('cml:atomArray', ns)
    for atom_el in atom_elements.findall('cml:atom', ns):
        atom_id = atom_el.get('id')
        atom_type = atom_el.get('elementType')
        hydrogen_count = int(atom_el.get('hydrogenCount'))
        molecule.hydrogenCount += hydrogen_count
        molecule.atoms[atom_id] = Atom(atom_id, atom_type, hydrogen_count)
        molecule.bonds_1 = hydrogen_count
    
    bond_elements = root.find('cml:bondArray', ns)
    for bond in bond_elements.findall('cml:bond', ns):
        atom_refs = bond.get('atomRefs2').split()
        order = bond.get('order')
        for atom_id in atom_refs:
            if order == "1":
                molecule.bonds_1 += 1
                molecule.atoms[atom_id].bonds1 += 1
            elif order == "2":
                molecule.bonds_2 += 1
                molecule.atoms[atom_id].bonds2 += 1
            elif order == "3":
                molecule.bonds_3 += 1
                molecule.atoms[atom_id].bonds3 += 1
            else:
                print("Not supported order")

    # add hydrogens
    for i in range(molecule.hydrogenCount):
        atom_id = f"h{i}"
        molecule.atoms[atom_id] = Atom(atom_id, "H", 0)
        molecule.atoms[atom_id].bonds1 = 1

    return molecule

chemElems = process_file("zwiazki.txt")
fails = 0
molecules = []
for chEl in chemElems:
    try:
        print(chEl.name)
        molecule = pybel.readstring("smi", chEl.SMILES)
        moleculeCML = molecule.write("cml")
        molecule = parseMolecule(chEl.name, moleculeCML)
        molecule.Print()
        molecules.append(molecule)
    except:
        print("fail: " + chEl.toString())
        fails += 1
        continue
print("Fails: " + str(fails))

with open("cmls.xml", "w") as f:
    for molecule in molecules:
        f.write(molecule.toStringAsCml())
