
import matplotlib.pyplot as plt
import seaborn as sns

def create_plots(df):

    plt.figure()
    sns.boxplot(x="drug_dose",y="efficacy_score",hue="genetic_risk",data=df)
    plt.title("Efficacy vs Dose by Genetic Risk")
    plt.savefig("efficacy_by_risk.png")

    plt.figure()
    sns.histplot(df["risk_probability"],bins=20,kde=True)
    plt.axvline(0.5)
    plt.title("Risk Probability Distribution")
    plt.savefig("risk_distribution.png")
