import pandas as pd

# 1. Clean columns names
def clean_columns(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(" ","_")
    return df


# 2. Standarize categorical values 
def clean_categorical (df):
    df['state'] = df['state'].replace ({
    'Cali': 'California',
    'AZ': 'Arizona',
    'WA': 'Washington'}) # I only include the variants present in my dataset to keep the code clean and avoid unnecessary mappings.

    df['gender'] = df['gender'].replace ({
        'Femal': 'F',
        'female': 'F',
        'Male': 'M'}) # I only include the variants present in my dataset to keep the code clean and avoid unnecessary mappings.

    df['education'] = df['education'].replace({
    'Bachelors': 'Bachelor'})

    df['vehicle_class'] = df['vehicle_class'].replace ({
        'Luxury SUV': 'Luxury',
        'Sports Car': 'Luxury',
        'Luxury Car': 'Luxury'})
    
    return df


# 3. Clean customer lifetime value
def clean_customer_lifetime_value(df):
    df['customer_lifetime_value'] = df['customer_lifetime_value'].astype(str)
    df['customer_lifetime_value'] = df['customer_lifetime_value'].str.replace('%','', regex = False)
    return df


# 4. Clean number of open complaints
def clean_number_of_open_complaints(df):
     df['number_of_open_complaints'] = df['number_of_open_complaints'].apply(
        lambda x: str(x).split('/')[1] if pd.notna(x) and '/' in str(x) else x)
     df['number_of_open_complaints'] = pd.to_numeric(
        df['number_of_open_complaints'], errors='coerce')
     return df


# 5. Handle missing values
def clean_missing_values(df):
    df = df.dropna(how = "all")
    df["gender"] = df["gender"].fillna("Unknown") 
    return df


# 6. Formatting data types
def format_data_types(df):
    df['customer_lifetime_value'] = pd.to_numeric(
        df['customer_lifetime_value'], errors='coerce') # To be able to calculate the median to fill the missing values in this column.
    df["customer_lifetime_value"] = df["customer_lifetime_value"].fillna(df["customer_lifetime_value"].median()) # After this all the nulls are handled.
    numerical_columns = ["customer_lifetime_value", "income", "monthly_premium_auto", "number_of_open_complaints", "total_claim_amount"]
    df[numerical_columns] = df[numerical_columns].astype(int)
    return df

# 6. Main function
def clean_data(df): # This is the main function. It returns the cleaning data from the Dataframe.
    df = clean_columns(df)
    df = clean_categorical (df)
    df = clean_customer_lifetime_value(df)
    df = clean_number_of_open_complaints(df)
    df = clean_missing_values(df)
    df = format_data_types(df)
    return df

