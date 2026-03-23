import pandas as pd
import numpy as np

def clean_titanic_data(input_file, output_file):
    # 1. Load the dataset
    print(f"Loading dataset: {input_file}")
    df = pd.read_csv(input_file)
    
    # 2. Initial exploration
    print("\n--- Initial Data Structure (.head()) ---")
    print(df.head())
    
    print("\n--- Data Info (.info()) ---")
    print(df.info())
    
    # 3. Identify missing values
    print("\n--- Missing Values Count ---")
    missing_values = df.isnull().sum()
    print(missing_values)
    
    # 4. Clean missing values
    print("\nCleaning missing values...")
    # Age: Fill with median (numeric)
    df['Age'] = df['Age'].fillna(df['Age'].median())
    
    # Cabin: Drop if too many missing values (irrelevant for simple analysis)
    if 'Cabin' in df.columns:
        df.drop(columns=['Cabin'], inplace=True)
        print("Dropped 'Cabin' column due to excessive missing values.")
        
    # Embarked: Fill with mode (categorical)
    if 'Embarked' in df.columns:
        df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
    
    # 5. Remove duplicates
    initial_count = len(df)
    df.drop_duplicates(inplace=True)
    final_count = len(df)
    print(f"\nRemoved {initial_count - final_count} duplicate rows.")
    
    # 6. Convert datatypes (Example: Ensure Survived is categorical or int)
    # Note: Titanic dataset doesn't have dates, but we can ensure types are correct
    df['Survived'] = df['Survived'].astype(int)
    
    # 7. Create new columns using logic
    # Example: Create 'IsAlone' column
    if 'SibSp' in df.columns and 'Parch' in df.columns:
        df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
        df['IsAlone'] = np.where(df['FamilySize'] == 1, 1, 0)
        print("Created 'FamilySize' and 'IsAlone' columns.")
    
    # 8. Save cleaned dataset
    df.to_csv(output_file, index=False)
    print(f"\nCleaned dataset saved to: {output_file}")
    
    # Final verification
    print("\n--- Final Missing Values Count ---")
    print(df.isnull().sum())
    
    return df

if __name__ == "__main__":
    input_csv = "titanic.csv"
    output_csv = "cleaned_data.csv"
    clean_titanic_data(input_csv, output_csv)
