import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('customer churn.csv')
print(df.head())
df.info()

#Replacing blanks with 0 as tenure is 0 and total no of charges are reccorded
df["TotalCharges"] = df["TotalCharges"].replace(" ",0)

# Converting the object datatypes into float
df["TotalCharges"] = df["TotalCharges"].astype("float")
df.info()

# To check null values
print(df.isnull().sum().sum())

# To check the mathematical values(count,min,max,std,mean)
print(df.describe())


# To check the duplicates values
print(df.duplicated().sum())
print(df["customerID"].duplicated().sum())# check whether restricted on duplicated


# converted 0 and 1 values of senior citizen to yes/no to make it easier to understand

def conv(value):
    if value == 1:
        return "yes"
    else:
        return "no"

df["SeniorCitizen"] = df["SeniorCitizen"].apply(conv) 
print(df.head(30))


ax = sns.countplot(x = "Churn", data = df)
ax.bar_label(ax.containers[0])
plt.title("count of customer by churn")
plt.show()

#from the given pie chart we can conclude that 26.545 of our customer have chured out
plt.figure(figsize = (3,4))
gb = df.groupby("Churn").agg({"Churn":"count"})
plt.pie(gb["Churn"],labels = gb.index, autopct = "%1.2f%%")
plt.title("Percentage of Churned Customers", fontsize = 10)
plt.show()

#now let's explore the reason behind why the customers have churned out
#(1)based on gender specific
'''
plt.figure(figsize=(3,3))
sns.countplot(x = 'gender',data = df, hue = 'Churn')
plt.title(" Churned By Gender")
plt.show()
'''
#(2)based on senior citizen

bx = sns.countplot(x = "SeniorCitizen", data = df,hue = "Churn")
bx.bar_label(bx.containers[0])
plt.title("Churned by Senior Citizen")
plt.show()
#Comparative a greater percentage of people in senior citizen category have churned.

#(3)based on tenure

plt.figure(figsize = (3,3))
sns.histplot(x = "tenure", data = df,bins = 72, hue = "Churn")
plt.show()
#people who have used our services for a long time have stayed and people who have used our services #1 or 2 months have churned

#(4)Based on contract
sns.countplot(x = "Contract", data = df, hue = "Churn", palette="dark:red")
plt.title("Churned by Contract based")
plt.show()
#people who have month to month contract are likely to churn then from those who have one or two years of contract.

#Used to see all the columns
print(df.columns.values)


columns = ['PhoneService', 'MultipleLines', 'InternetService', 'OnlineSecurity',
           'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV',
           'StreamingMovies']

# Set up the subplots grid: 3 rows x 3 columns
fig, axes = plt.subplots(nrows=3, ncols=3, figsize=(12, 6))
axes = axes.flatten()  # Flatten to 1D array for easy iteration

# Create count plots
for i, col in enumerate(columns):
    sns.countplot(data=df, x=col, ax=axes[i], palette='Set2', hue = "Churn")
    axes[i].set_title(col)
    axes[i].tick_params(axis='x')

plt.tight_layout()
plt.show()
''' customers without additional services like tech support, online security, or backups tend to churn more.
Notably, churn is higher among users with Fiber optic internet and those who have no additional services.
Conversely, customers without internet service tend to have lower churn rates.
'''


plt.figure(figsize=(3,3))
sns.countplot(x = 'PaymentMethod',data = df, hue = 'Churn')
plt.title(" Churned Customers Payment Method")
plt.show()
#customers are likely to churn when he is using electric check as a payment method.



























   
