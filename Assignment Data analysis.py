import pandas as pd
import numpy as np

df = pd.read_csv('loans_dataset.csv')
#Part A
Required_cols = [
     'interest_rate', 'verified_income', 'total_credit_utilized', 'total_credit_limit', 'public_record_bankrupt', 'loan_purpose', 'term', 'inquiries_last_12m', 'issue_month', 'annual_income', 'loan_amount', 'grade', 'emp_length', 'homeownership'
     ]
df_clean = df[required_cols].copy()
df_clean = df_clean.rename(columns={'inquireies_last_12m': 'credit_checks'})

#Part B.2
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('loans_dataset.csv')
sns.set_theme(style="whitegrid")

# Histogram
plt.figure(figsize=(10, 6))
sns.histplot(df['interest_rate'], bins=30, kde=True, color='skyblue')
plt.title('Distribution of Interest Rate')
plt.xlabel('Interest Rate (%)')
plt.savefig('hist_interest_rate.png')

plt.figure(figsize=(10, 6))
upper_limit = df['annual_income'].quantile(0.99)
sns.histplot(df[df['annual_income'] <= upper_limit]['annual_income'], bins=30, kde=True, color='salmon')
plt.title('Distribution of Annual Income (Clipped at 99th Percentile)')
plt.xlabel('Annual Income ($)')
plt.savefig('hist_annual_income.png')

# Scatterplot
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='annual_income', y='interest_rate', alpha=0.3)
plt.title('Interest Rate vs Annual Income')
plt.xlim(0, upper_limit)
plt.savefig('scatter_rate_vs_income.png')

plt.figure(figsize=(10, 6))
dti_upper = df['debt_to_income'].quantile(0.99)
sns.scatterplot(data=df[df['debt_to_income'] <= dti_upper], x='debt_to_income', y='interest_rate', alpha=0.3)
plt.title('Interest Rate vs Debt-to-Income Ratio')
plt.savefig('scatter_rate_vs_dti.png')

# Boxplot
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='grade', y='interest_rate', order=sorted(df['grade'].unique()))
plt.title('Interest Rate by Loan Grade')
plt.savefig('boxplot_rate_by_grade.png')

plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='verified_income', y='interest_rate')
plt.title('Interest Rate by Income Verification Status')
plt.savefig('boxplot_rate_by_verified.png')

plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='homeownership', y='interest_rate')
plt.title('Interest Rate by Homeownership Status')
#Part B 3
df_clean['credit_util']=dfclean['total_credit_utilised'] / df_clean['total_credit_limit']
df_clean.loc[df_clean['total_credit_limit'] = 0 'credit_util'] = 0
df_clean['banklruptcy_dummy'] = df_clean['public_record_bankrupt'] = 1

Part C

import statsmodels.formula.api as smf
model1 = smf.ols('interest_rate ~ debt_to_income', data=df_clean).fit()
model2 - smf.ols('interest_rate ~ banckruptcy_dumy', data+df_clean.fit()
model3 = smf.ols('interest_rate ~ verified_income', data=df_clean.fit()
model4 + smf.ols('interest_rate ~ debt_to_income + credit_util + bankruptcy_dummy + annual_income + loan_amount + c(term) + grade + emp_lenght + homeownership + loan_purpose + credit_checks' data=df_cleanm.fit()

#Part E
df['credit_age'] = 2024 - df['earliest_credit_line']

import statsmodels.formula.api as smf
model_e = smf.ols('interest_rate ~ credit_age + legal_financial_failures + total_collection_amount_ever + annual_income', data=df).fit()
                 

plt.savefig('boxplot_rate_by_homeownership.png')

