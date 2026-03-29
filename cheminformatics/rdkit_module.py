
from rdkit import Chem
from rdkit.Chem import Descriptors

def compute_descriptors(smiles):

    mol = Chem.MolFromSmiles(smiles)

    return {
        "mw": Descriptors.MolWt(mol),
        "logp": Descriptors.MolLogP(mol),
        "tpsa": Descriptors.TPSA(mol),
        "hbd": Descriptors.NumHDonors(mol),
        "hba": Descriptors.NumHAcceptors(mol)
    }

def lipinski(desc):

    return (
        desc["mw"] <= 500 and
        desc["logp"] <= 5 and
        desc["hbd"] <= 5 and
        desc["hba"] <= 10
    )
