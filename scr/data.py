import pandas as pd

df = pd.read_csv(r'C:\Users\Tim\Desktop\projects\forecasting_customer_churn\data\WA_Fn-UseC_-Telco-Customer-Churn.csv')

mapping = {'Yes':1,'No':0,'Male':1,'Female':0,'No phone service':2,'DSL':1,'Fiber optic':2,'Month-to-month':1,'One year':0,'Electronic check':0,'Mailed check':1,'Bank transfer (automatic)':2,'Credit card (automatic)':3,'No internet service':2,'Two year':2}
df = df.replace(mapping).drop('customerID', axis=1)
df.iloc[:, :-2].astype(int)
df.to_csv(r'C:\Users\Tim\Desktop\projects\forecasting_customer_churn\data\New_WA_Fn-UseC_-Telco-Customer-Churn.csv')

