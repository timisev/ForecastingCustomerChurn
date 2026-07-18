from sklearn import metrics, svm
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn import datasets

df = pd.read_csv(r'C:\Users\Tim\Desktop\projects\forecasting_customer_churn\data\New_WA_Fn-UseC_-Telco-Customer-Churn.csv')

df.drop('TotalCharges', axis=1, inplace=True)
X_train, X_test, y_train, y_test = train_test_split(df.iloc[:, :-1], df['Churn'])

dtc = DecisionTreeClassifier(max_depth=5)

dtc.fit(X_train, y_train)

print(metrics.classification_report(y_train, dtc.predict(X_train)))
print('----------------------------------------')
print(metrics.classification_report(y_test, dtc.predict(X_test)))
print('------------------------------------------------------------------------')
print('------------------------------------------------------------------------')

