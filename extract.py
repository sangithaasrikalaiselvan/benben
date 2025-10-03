import pandas as pd

# Load dataset
df = pd.read_csv("C:\\Users\\sangi\\Downloads\\provider_final_features (2).csv")

# Columns you want to extract (provider level features)
provider_features = [
    'is_inpatient', 
    'is_groupcode', 
    'ChronicCond_rheumatoidarthritis',
    'Beneficiaries_Count', 
    'DeductibleAmtPaid', 
    'InscClaimAmtReimbursed',
    'ChronicCond_Alzheimer', 
    'ChronicCond_IschemicHeart', 
    'Days_Admitted', 
    'ChronicCond_stroke',
    'PotentialFraud'
]

# Select only those columns
df_provider = df[provider_features]

# Convert Yes/No to 0/1 in df_provider
df_provider['Fraud_Label'] = df_provider['PotentialFraud'].map({'Yes': 1, 'No': 0})

# (Optional) drop the old PotentialFraud column if you want
df_provider = df_provider.drop(columns=['PotentialFraud'])

# Save into new file
df_provider.to_csv("provider_features.csv", index=False)

print("✅ Extracted provider-level features with Fraud_Label saved as provider_features.csv")
print(df_provider.head())
