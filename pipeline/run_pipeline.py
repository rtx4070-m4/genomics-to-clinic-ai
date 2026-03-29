
from bioinformatics.ngs_module import analyze_sequence
from cheminformatics.rdkit_module import compute_descriptors, lipinski
from models.risk_model import train_model
from utils.visualization import create_plots

def run_pipeline():

    print("=== FAANG Genomics-to-Clinic AI System ===")

    print("\nBIOINFORMATICS")
    bio = analyze_sequence("data/raw/example_sequence.fasta")
    print(bio)

    print("\nCHEMINFORMATICS")
    smiles = "CC(=O)OC1=CC=CC=C1C(=O)O"
    desc = compute_descriptors(smiles)
    print(desc)
    print("Lipinski PASS:",lipinski(desc))

    print("\nCLINICAL ML MODEL")
    model,df,score = train_model("data/raw/synthetic_clinical_data.csv")
    print("Model accuracy:",score)

    create_plots(df)
    print("Plots generated.")
