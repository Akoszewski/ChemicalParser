from openbabel import pybel
import xml.etree.ElementTree as ET
from collections import defaultdict
import sys

class ChemElement:
    def __init__(self, name, SMILES):
        self.name = name
        self.SMILES = SMILES
    def toString(self):
        return self.name + " " + self.SMILES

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
    def __init__(self, name, smiles):
        self.name = name
        self.smiles = smiles
        self.atoms = {}
        self.hydrogenCount = 0
        self.bonds_1 = 0
        self.bonds_2 = 0
        self.bonds_3 = 0
        self.info = "Error: Not parsed yet"
        self.cml = self.smilesToCml(self.smiles)
        self.parseCML(self.cml)

    def smilesToCml(self, smiles):
        try:
            mol = pybel.readstring("smi", smiles)
            return mol.write("cml")
        except:
            return f"Error: Failed to convert {smiles} to CML\n"

    def parseCML(self, moleculeCML):
        if "Error" in moleculeCML:
            self.info = moleculeCML
            return
        root = ET.fromstring(moleculeCML)
        ns = {'cml': "http://www.xml-cml.org/schema"}
        atom_elements = root.find('cml:atomArray', ns)
        for atom_el in atom_elements.findall('cml:atom', ns):
            atom_id = atom_el.get('id')
            atom_type = atom_el.get('elementType')
            hydrogen_count = int(atom_el.get('hydrogenCount'))
            self.hydrogenCount += hydrogen_count
            self.atoms[atom_id] = Atom(atom_id, atom_type, hydrogen_count)
            self.bonds_1 += hydrogen_count
        bond_elements = root.find('cml:bondArray', ns)
        if bond_elements is not None:
            for bond in bond_elements.findall('cml:bond', ns):
                atom_refs = bond.get('atomRefs2').split()
                order = bond.get('order')
                if order == "1":
                    self.bonds_1 += 1
                elif order == "2":
                    self.bonds_2 += 1
                elif order == "3":
                    self.bonds_3 += 1
                for atom_id in atom_refs:
                    if order == "1":
                        self.atoms[atom_id].bonds1 += 1
                    elif order == "2":
                        self.atoms[atom_id].bonds2 += 1
                    elif order == "3":
                        self.atoms[atom_id].bonds3 += 1
                    else:
                        print("Not supported order")
        # add hydrogens
        for i in range(self.hydrogenCount):
            atom_id = f"h{i}"
            self.atoms[atom_id] = Atom(atom_id, "H", 0)
            self.atoms[atom_id].bonds1 = 1
        self.sortAtoms()
        self.prepareInfo()

    def sortAtoms(self):
        self.atoms = dict(sorted(self.atoms.items(), key=lambda item: item[1].type, reverse=False))

    def prepareInfo(self):
        atom_count_map = {}
        for atom in self.atoms.values():
            atom_count_map[atom.toString()] = 0
        for atom in self.atoms.values():
            atom_count_map[atom.toString()] += 1

        strout = ""
        for key, value in atom_count_map.items():
            strout += f"{value} x {key}\n"
        strout += f"Wiazania pojedyncze: {self.bonds_1}\n"
        strout += f"Wiazania podwojne: {self.bonds_2}\n"
        strout += f"Wiazania potrojne: {self.bonds_3}\n"
        self.info = strout

    def toString(self):
        return f"{self.name}\n{self.info}\n"

    def Print(self):
        print(self.toString())
    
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
