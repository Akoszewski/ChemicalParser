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

class Molecule:
    def __init__(self, cml):
        self.CML = cml
        self.atoms = {}
        self.hydrogenCount = 0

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

def parseMolecule(moleculeCML):
    root = ET.fromstring(moleculeCML)
    ns = {'cml': "http://www.xml-cml.org/schema"}  # Namespace

    molecule = Molecule(moleculeCML)
    atom_elements = root.find('cml:atomArray', ns)
    for atom_el in atom_elements.findall('cml:atom', ns):
        atom_id = atom_el.get('id')
        atom_type = atom_el.get('elementType')
        hydrogen_count = int(atom_el.get('hydrogenCount'))
        molecule.hydrogenCount += hydrogen_count
        molecule.atoms[atom_id] = Atom(atom_id, atom_type, hydrogen_count)

    bond_elements = root.find('cml:bondArray', ns)
    for bond in bond_elements.findall('cml:bond', ns):
        atom_refs = bond.get('atomRefs2').split()
        order = bond.get('order')
        for atom_id in atom_refs:
            if order == "1":
                molecule.atoms[atom_id].bonds1 += 1
            elif order == "2":
                molecule.atoms[atom_id].bonds2 += 1
            elif order == "3":
                molecule.atoms[atom_id].bonds3 += 1
            else:
                print("Not supported order")
    return molecule

def calculateRequirements(moleculeCML):
    requirements = []
    molecule = parseMolecule(moleculeCML)
    for atom in molecule.atoms.values():
        print(atom.toString())
    print(f"{molecule.hydrogenCount} x H(1, 0, 0)")
    print("")
    return requirements

chemElems = process_file("zwiazki.txt")
fails = 0
for chEl in chemElems:
    try:
        print(chEl.name)
        molecule = pybel.readstring("smi", chEl.SMILES)
        moleculeCML = molecule.write("cml")
        # print(moleculeCML)
        requirements = calculateRequirements(moleculeCML)
    except:
        print("fail: " + chEl.toString())
        fails += 1
        continue
print("Fails: " + str(fails))
